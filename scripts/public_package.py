"""Build or check a public source bundle offline with Python's standard library."""
# SPDX-License-Identifier: AGPL-3.0-only

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import sys
import unicodedata
import zipfile
import zlib

MANIFEST = "PUBLIC-MANIFEST.json"
STAMP = (1980, 1, 1, 0, 0, 0)
MAX_FILE = 32 * 1024**2
MAX_TOTAL = 128 * 1024**2
MAX_MEMBERS = 512
MAX_ARCHIVE = MAX_TOTAL + 1024**2
LICENSE = "AGPL-3.0-only"
CORE_SKILLS = (
    "code-review", "diagnosing-bugs", "domain-modeling", "writing-for-agents", "work-dispatch",
    "agent-recovery", "ledger-reconcile", "feedback", "pm-management", "work-goal",
)
LEGACY_CORE_COUNTS = {
    "0.2.1": 5, "0.3.0": 5, "0.3.1": 7, "0.3.2": 7, "0.3.3": 8,
    "0.3.4": 9, "0.3.5": 9, "0.4.0": 9,
}
REQUIRED = {
    "README.md", "README.zh-CN.md", "assets/hero.png", "release.json", "LICENSE",
    "third_party/mattpocock/LICENSE.txt", "scripts/public_package.py",
}
HANDOFF_FILES = {
    f"optional/forge-controller-handoff/{name}"
    for name in ("SKILL.md", "binding.md", "transfer.md")
}
RELOADED_FILES = {
    f"optional/reloaded/{name}.md"
    for name in ("README", "GOVERNANCE", "RUNTIME", "VALIDATORS", "SMOKE")
}
RELOADED_SINCE = (1, 2, 0)
PROJECT_ROOT_LIMITS = {"AGENTS.md": 31_000, "templates/project/AGENTS.md": 2_500}
VERSION = re.compile(r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}")
SHA256 = re.compile(r"[0-9a-f]{64}")
DEVICE = re.compile(r"(?:con|prn|aux|nul|com[0-9]|lpt[0-9]|conin\$|conout\$)(?:\..*)?")


def canonical(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_object(data, label):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result

    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=unique)
    except (UnicodeError, ValueError, RecursionError):
        raise ValueError(f"{label}: invalid JSON") from None
    if not isinstance(value, dict):
        raise ValueError(f"{label}: expected an object")
    return value


def safe_name(name):
    if not isinstance(name, str) or len(name) > 240:
        raise ValueError("Invalid portable path")
    for part in name.split("/"):
        key = unicodedata.normalize("NFKC", part).casefold()
        if (
            not key or key in {".", "..", ".git", "git~1"} or key.endswith((" ", "."))
            or any(c in key for c in '\\/:<>"|?*')
            or any(unicodedata.category(c).startswith("C") for c in part)
            or DEVICE.fullmatch(key)
            or part != unicodedata.normalize("NFC", part)
        ):
            raise ValueError("Invalid portable path")


def validate_names(names):
    # Check each prefix as well as the leaf: Docs/a and docs/b conflict on Windows.
    prefixes = {}
    leaves = set()
    for name in names:
        safe_name(name)
        if name in leaves:
            raise ValueError("Duplicate member path")
        leaves.add(name)
        parts = name.split("/")
        for end in range(1, len(parts) + 1):
            prefix = "/".join(parts[:end])
            key = unicodedata.normalize("NFKC", prefix).casefold()
            if prefixes.setdefault(key, prefix) != prefix:
                raise ValueError("Case or Unicode collision in member paths")
    for name in leaves:
        parts = name.split("/")
        if any("/".join(parts[:end]) in leaves for end in range(1, len(parts))):
            raise ValueError("File and directory paths collide")


def plain_stat(path):
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
        raise ValueError("Symbolic link or reparse point rejected")
    return info


def local_path(path):
    path = Path(path).absolute()
    if ".." in path.parts or str(path).startswith(("\\\\", "//")):
        raise ValueError("Use a normalized local filesystem path")
    for entry in reversed((path, *path.parents)):
        if os.path.lexists(entry):
            plain_stat(entry)
    return path


def read_file(path, limit=MAX_FILE):
    info = plain_stat(path)
    if not stat.S_ISREG(info.st_mode) or info.st_size > limit:
        raise ValueError("Expected a bounded regular file")
    with path.open("rb") as stream:
        data = stream.read(info.st_size + 1)
    if len(data) != info.st_size:
        raise ValueError("File changed while reading")
    return data


def directories_for(names):
    return {name.rsplit("/", i)[0] for name in names for i in range(1, name.count("/") + 1)}


def read_tree(path, *, ignore_git=False):
    root = local_path(path)
    if not root.is_dir():
        raise ValueError("Expected a source directory")
    files, directories = {}, set()
    total = 0

    def visit(directory):
        nonlocal total
        for entry in directory.iterdir():
            info = plain_stat(entry)
            relative = entry.relative_to(root).as_posix()
            if ignore_git and relative == ".git":
                if not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode)):
                    raise ValueError("Invalid repository metadata path")
                continue
            safe_name(relative)
            if len(directories) + len(files) >= 2 * MAX_MEMBERS:
                raise ValueError("Too many source entries")
            if stat.S_ISDIR(info.st_mode):
                directories.add(relative)
                visit(entry)
            else:
                data = read_file(entry)
                total += len(data)
                if len(files) >= MAX_MEMBERS or total > MAX_TOTAL:
                    raise ValueError("Public source exceeds size limits")
                files[relative] = data

    visit(root)
    validate_names(files)
    if directories != directories_for(files):
        raise ValueError("Unexpected empty directory in public source")
    return files


def check_optional_inventory(version_parts, files):
    expected = set()
    if version_parts >= (0, 5, 3):
        expected |= HANDOFF_FILES
    if version_parts >= RELOADED_SINCE:
        expected |= RELOADED_FILES
    actual = {
        path for path in files
        if unicodedata.normalize("NFKC", path.split("/", 1)[0]).casefold() == "optional"
    }
    if actual != expected:
        raise ValueError("Public optional inventory does not match the product version")


def release_identity(files, *, allow_legacy=False):
    if "release.json" not in files:
        raise ValueError("Required public source files are missing")
    data = json_object(files["release.json"], "public release.json")
    version = data.get("product_version")
    if not isinstance(version, str) or not VERSION.fullmatch(version):
        raise ValueError("Invalid public release identity")
    legacy_count = LEGACY_CORE_COUNTS.get(version)
    if legacy_count is not None and not allow_legacy:
        raise ValueError("Historical public release needs legacy comparison mode")
    core = CORE_SKILLS if legacy_count is None else CORE_SKILLS[:legacy_count]
    required = REQUIRED | {f"skills/forge-{name}/SKILL.md" for name in core}
    version_parts = tuple(map(int, version.split(".")))
    check_optional_inventory(version_parts, files)
    if version_parts >= (1, 1, 0):
        required |= PROJECT_ROOT_LIMITS.keys()
    if not required <= files.keys():
        raise ValueError("Required public source files are missing")
    if (
        set(data) != {"schema_version", "product_version", "public_revision", "license", "core_skills"}
        or type(data["schema_version"]) is not int or data["schema_version"] != 1
        or type(data["public_revision"]) is not int or not 1 <= data["public_revision"] <= 999_999
        or data["license"] != LICENSE or data["core_skills"] != list(core)
    ):
        raise ValueError("Invalid public release identity")
    if version_parts >= (1, 1, 0):
        for path, ceiling in PROJECT_ROOT_LIMITS.items():
            check_project_root(path, files[path], ceiling)
    return {key: data[key] for key in ("product_version", "public_revision")}


def check_project_root(path, data, ceiling):
    if len(data) > ceiling:
        raise ValueError(f"{path}: project root exceeds {ceiling} bytes")
    try:
        text = data.decode("utf-8")
    except UnicodeError:
        raise ValueError(f"{path}: expected UTF-8 project root") from None
    if text.startswith("\ufeff") or "\r" in text or "\0" in text:
        raise ValueError(f"{path}: invalid public text encoding or line endings")
    if not text.strip():
        raise ValueError(f"{path}: empty project root")


def make_manifest(files, *, allow_legacy=False):
    validate_names([*files, MANIFEST])
    identity = release_identity(files, allow_legacy=allow_legacy)
    items = [
        {"path": name, "bytes": len(data), "sha256": digest(data)}
        for name, data in sorted(files.items())
    ]
    return {
        "schema_version": 1, "kind": "public-source", **identity,
        "tree_sha256": digest(canonical(items)), "files": items,
    }


def verify_files(files, *, allow_legacy=False):
    if MANIFEST not in files:
        raise ValueError("Missing public source manifest")
    expected = make_manifest(
        {name: data for name, data in files.items() if name != MANIFEST}, allow_legacy=allow_legacy,
    )
    if files[MANIFEST] != canonical(expected):
        raise ValueError("Public manifest does not match the exact file set and bytes")
    return expected


def member_info(name, stamp):
    info = zipfile.ZipInfo(name, date_time=stamp)
    info.create_system = 3
    info.external_attr = (stat.S_IFREG | 0o644) << 16
    return info


def pack(files, *, compression=zipfile.ZIP_DEFLATED):
    validate_names(files)
    if (
        len(files) > MAX_MEMBERS or sum(map(len, files.values())) > MAX_TOTAL
        or any(len(data) > MAX_FILE for data in files.values())
    ):
        raise ValueError("Public source exceeds size limits")
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        for name, data in sorted(files.items()):
            archive.writestr(member_info(name, STAMP), data, compress_type=compression, compresslevel=9)
    return stream.getvalue()


def read_canonical_zip(data, archive, *, stamp):
    """Check the writer's ZIP framing and decode the received streams exactly once."""
    members = archive.infolist()
    names = [info.orig_filename for info in members]
    if names != sorted(set(names)) or any(info.filename != info.orig_filename or info.is_dir() for info in members):
        raise ValueError("ZIP members must be unique files in sorted order")
    methods = {info.compress_type for info in members}
    if methods not in ({zipfile.ZIP_DEFLATED}, {zipfile.ZIP_STORED}):
        raise ValueError("Unexpected archive compression")
    method, = methods
    received = memoryview(data)
    canonical = io.BytesIO()
    files = {}
    with zipfile.ZipFile(canonical, "w") as expected:
        for member in members:
            info = member_info(member.filename, stamp)
            info.header_offset = canonical.tell()
            info.compress_type = method
            info.compress_size = member.compress_size
            info.file_size = member.file_size
            info.CRC = member.CRC
            # Use the same ZIP64 selection as the seekable zipfile writer.
            header = info.FileHeader(zip64=info.file_size * 1.05 > zipfile.ZIP64_LIMIT)
            start = info.header_offset + len(header)
            end = start + info.compress_size
            if (
                info.header_offset != member.header_offset or end > archive.start_dir
                or received[info.header_offset:start] != header
            ):
                raise ValueError("Archive bytes are not the canonical ZIP layout")
            compressed = received[start:end]
            if method == zipfile.ZIP_DEFLATED:
                decoder = zlib.decompressobj(-zlib.MAX_WBITS)
                try:
                    payload = decoder.decompress(compressed, info.file_size + 1)
                except (zlib.error, OverflowError):
                    raise ValueError("Malformed ZIP member or CRC mismatch") from None
                if not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
                    raise ValueError("Malformed ZIP member or CRC mismatch")
            else:
                payload = bytes(compressed)
            if len(payload) != info.file_size or zlib.crc32(payload) != info.CRC:
                raise ValueError("Malformed ZIP member or CRC mismatch")
            files[info.filename] = payload
            canonical.write(header)
            canonical.write(compressed)
            # Supply the written entries to zipfile's central directory writer.
            expected.filelist.append(info)
        expected.start_dir = canonical.tell()
    if canonical.getbuffer() != received:
        raise ValueError("Archive bytes are not the canonical ZIP layout")
    return method, files


def read_archive(data, *, allow_legacy=False):
    if len(data) > MAX_ARCHIVE:
        raise ValueError("Public archive exceeds size limit")
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            members = archive.infolist()
            if len(members) > MAX_MEMBERS:
                raise ValueError("Too many archive members")
            validate_names(info.orig_filename for info in members)
            if sum(info.file_size for info in members) > MAX_TOTAL:
                raise ValueError("Public archive exceeds size limit")
            if any(info.file_size > MAX_FILE for info in members):
                raise ValueError("Public archive exceeds member size limit")
            _, files = read_canonical_zip(data, archive, stamp=STAMP)
    except (zipfile.BadZipFile, zlib.error, UnicodeError, NotImplementedError, RuntimeError, EOFError):
        raise ValueError("Malformed public archive or CRC mismatch") from None
    return verify_files(files, allow_legacy=allow_legacy)


def archive_name(identity):
    return f"skill-forge-public-{identity['product_version']}-r{identity['public_revision']}.zip"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="Create a new ZIP from a verified public source tree")
    build.add_argument("tree", type=Path)
    build.add_argument("output", type=Path)
    verify = commands.add_parser("verify", help="Verify a public directory or source ZIP")
    verify.add_argument("candidate", type=Path)
    verify.add_argument("--tree-sha256", help="Expected tree digest from a trusted release")
    verify.add_argument("--zip-sha256", help="Expected ZIP digest from a trusted release")
    args = parser.parse_args()
    try:
        if args.command == "build":
            tree, output = local_path(args.tree), local_path(args.output)
            if output.is_relative_to(tree):
                raise ValueError("Write the archive outside the source tree")
            files = read_tree(tree, ignore_git=True)
            manifest = verify_files(files)
            data = pack(files)
            with output.open("xb") as stream:
                stream.write(data)
            zip_hash = digest(data)
        else:
            candidate = local_path(args.candidate)
            if candidate.is_dir():
                manifest = verify_files(read_tree(candidate, ignore_git=True), allow_legacy=True)
                zip_hash = None
            else:
                data = read_file(candidate, MAX_ARCHIVE)
                manifest, zip_hash = read_archive(data, allow_legacy=True), digest(data)
            if args.tree_sha256 is not None and args.tree_sha256 != manifest["tree_sha256"]:
                raise ValueError("Public tree SHA-256 does not match the expected digest")
            if args.zip_sha256 is not None and args.zip_sha256 != zip_hash:
                raise ValueError("Public ZIP SHA-256 does not match the expected digest")
        print(json.dumps({
            "status": "PublicIntegrityVerified", "tree_sha256": manifest["tree_sha256"],
            "zip_sha256": zip_hash, "files": len(manifest["files"]),
        }))
        return 0
    except (ValueError, OSError) as error:
        message = str(error) if isinstance(error, ValueError) else "Filesystem operation failed"
        print(f"public_package: {message}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
