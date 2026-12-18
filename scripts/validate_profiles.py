#!/usr/bin/env python3
"""
Validate all community Bluetooth remote profiles under profiles/**/*.json
for compatibility with SYBR (Save Your Bluetooth Remotes).

Usage:
    python scripts/validate_profiles.py
"""

import json
import pathlib
import re
import sys

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
PROFILES_DIR = ROOT_DIR / "profiles"

MAX_FILE_BYTES = 32768  # 32 KB limit for internal Flash safety on SYBR
MAX_STEM_LEN = 32       # StorageManager::sanitizeFilename() cap
MAX_LCD_NAME_LEN = 25   # Recommended max profileName for Cardputer-Adv 240x135 LCD

STEM_RE = re.compile(r"^[A-Za-z0-9_-]+$")
BRAND_DIR_RE = re.compile(r"^[a-z0-9_-]+$")
HEX_RE = re.compile(r"^[0-9A-Fa-f]+$")

FORBIDDEN_PRIVACY_KEYS = {
    "mac",
    "macaddress",
    "blemac",
    "ownmac",
    "bond",
    "bonded",
    "bondkey",
    "bondkeys",
    "ltk",
    "irk",
    "peeraddress",
    "peeraddr",
    "peerid",
}

MODIFIER_COORDS = {(0, 2), (1, 2), (0, 3), (1, 3), (2, 3)}

KEY_VALUE_FIRST = [
    ["`", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-", "=", ""],
    ["", "q", "w", "e", "r", "t", "y", "u", "i", "o", "p", "[", "]", "\\"],
    ["", "", "a", "s", "d", "f", "g", "h", "j", "k", "l", ";", "'", ""],
    ["", "", "", "z", "x", "c", "v", "b", "n", "m", ",", ".", "/", " "],
]


def format_key_label(x: int, y: int, fn: bool) -> str:
    if x == 13 and y == 0:
        base = "Bksp"
    elif x == 0 and y == 1:
        base = "Tab"
    elif x == 13 and y == 2:
        base = "Enter"
    elif x == 13 and y == 3:
        base = "Space"
    elif x == 0 and y == 0:
        base = "Esc(`)"
    elif x == 11 and y == 2:
        base = "Up(;)"
    elif x == 11 and y == 3:
        base = "Dn(.)"
    elif x == 10 and y == 3:
        base = "Lt(,)"
    elif x == 12 and y == 3:
        base = "Rt(/)"
    else:
        ch = KEY_VALUE_FIRST[y][x]
        base = ch if ch else f"K({x},{y})"
    return f"Fn+{base}" if fn else base


def scan_forbidden_keys(obj: object, path: str, errors: list[str]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k.lower() in FORBIDDEN_PRIVACY_KEYS:
                errors.append(f"Privacy error at {path}.{k}: device addresses and pairing keys are forbidden")
            scan_forbidden_keys(v, f"{path}.{k}", errors)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            scan_forbidden_keys(item, f"{path}[{idx}]", errors)


def is_valid_hex(val: object, allow_empty: bool = False) -> bool:
    if not isinstance(val, str):
        return False
    if val == "":
        return allow_empty
    return len(val) % 2 == 0 and bool(HEX_RE.match(val))


def validate_profile(path: pathlib.Path) -> tuple[list[str], list[str], int]:
    errors: list[str] = []
    warnings: list[str] = []

    rel = path.relative_to(ROOT_DIR)
    rel_parts = path.relative_to(PROFILES_DIR).parts
    if len(rel_parts) != 2:
        errors.append(f"{rel}: expected path format profiles/<brand>/<FileName>.json")
    else:
        brand_dir = rel_parts[0]
        if not BRAND_DIR_RE.match(brand_dir):
            errors.append(f"{rel}: brand folder '{brand_dir}' must be lowercase [a-z0-9_-]")

    stem = path.stem
    if len(stem) > MAX_STEM_LEN:
        errors.append(f"{rel}: filename stem '{stem}' is {len(stem)} chars (max {MAX_STEM_LEN})")
    if not STEM_RE.match(stem):
        errors.append(f"{rel}: filename stem '{stem}' must match ^[A-Za-z0-9_-]+$")

    size = path.stat().st_size
    if size > MAX_FILE_BYTES:
        errors.append(f"{rel}: file size {size} bytes exceeds {MAX_FILE_BYTES} byte Flash limit")

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{rel}: invalid JSON ({exc})"], warnings, 0

    if not isinstance(data, dict):
        return [f"{rel}: top-level JSON must be an object"], warnings, 0

    scan_forbidden_keys(data, str(rel), errors)

    version = data.get("version")
    if not isinstance(version, int) or version < 1:
        errors.append(f"{rel}: missing/invalid integer 'version' >= 1")

    profile_name = data.get("profileName")
    if not isinstance(profile_name, str) or not profile_name.strip():
        errors.append(f"{rel}: missing non-empty string 'profileName'")
    elif len(profile_name) > MAX_LCD_NAME_LEN:
        warnings.append(
            f"{rel}: profileName '{profile_name}' is {len(profile_name)} chars "
            f"(recommend <= {MAX_LCD_NAME_LEN} to avoid LCD truncation)"
        )

    device_name = data.get("deviceName")
    if not isinstance(device_name, str):
        errors.append(f"{rel}: 'deviceName' must be a string")

    if not is_valid_hex(data.get("manufacturerData", ""), allow_empty=True):
        errors.append(f"{rel}: 'manufacturerData' must be empty or even-length hex")

    if not is_valid_hex(data.get("pnpId", ""), allow_empty=True):
        errors.append(f"{rel}: 'pnpId' must be empty or even-length hex")

    report_map = data.get("reportMap")
    if not is_valid_hex(report_map, allow_empty=False):
        errors.append(f"{rel}: 'reportMap' must be a non-empty even-length hex string")

    input_reports = data.get("inputReports")
    if not isinstance(input_reports, list):
        errors.append(f"{rel}: 'inputReports' must be a list")

    buttons = data.get("buttons")
    btn_count = 0
    if not isinstance(buttons, list) or len(buttons) == 0:
        errors.append(f"{rel}: 'buttons' must be a non-empty list")
    else:
        btn_count = len(buttons)
        seen_keys: dict[tuple[int, int, bool], str] = {}
        for i, btn in enumerate(buttons):
            if not isinstance(btn, dict):
                errors.append(f"{rel}: buttons[{i}] must be an object")
                continue
            b_name = btn.get("name")
            if not isinstance(b_name, str) or not b_name.strip():
                errors.append(f"{rel}: buttons[{i}].name must be a non-empty string")
            if not isinstance(btn.get("reportId"), int):
                errors.append(f"{rel}: buttons[{i}].reportId must be an integer")
            b_data = btn.get("data")
            if not is_valid_hex(b_data, allow_empty=False):
                errors.append(f"{rel}: buttons[{i}].data must be a non-empty even-length hex string")
            rel_len = btn.get("releaseLength")
            if not isinstance(rel_len, int) or rel_len < 0:
                errors.append(f"{rel}: buttons[{i}].releaseLength must be a non-negative integer")

            kx = btn.get("keyX")
            ky = btn.get("keyY")
            kfn = btn.get("keyFn", False)
            klabel = btn.get("keyLabel", "")
            if not isinstance(kx, int) or not isinstance(ky, int) or not isinstance(kfn, bool) or not isinstance(klabel, str):
                errors.append(f"{rel}: buttons[{i}] has invalid keyX/keyY/keyFn/keyLabel types")
                continue

            if kx == -1 and ky == -1:
                if klabel != "":
                    errors.append(f"{rel}: buttons[{i}] ({b_name}) is unbound so keyLabel must be empty")
            elif 0 <= kx < 14 and 0 <= ky < 4:
                if (kx, ky) in MODIFIER_COORDS:
                    errors.append(f"{rel}: buttons[{i}] ({b_name}) cannot bind modifier-only key ({kx},{ky})")
                expected_label = format_key_label(kx, ky, kfn)
                if klabel != expected_label:
                    errors.append(
                        f"{rel}: buttons[{i}] ({b_name}) keyLabel '{klabel}' != expected '{expected_label}'"
                    )
                coord = (kx, ky, kfn)
                if coord in seen_keys:
                    errors.append(
                        f"{rel}: duplicate key binding '{klabel}' ({coord}) on '{b_name}' and '{seen_keys[coord]}'"
                    )
                else:
                    seen_keys[coord] = str(b_name)
            else:
                errors.append(f"{rel}: buttons[{i}] ({b_name}) has out-of-range key coords ({kx},{ky})")

    meta = data.get("metadata")
    if not isinstance(meta, dict):
        errors.append(f"{rel}: missing 'metadata' object")
    else:
        for req_key in ("brand", "name", "model"):
            val = meta.get(req_key)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{rel}: metadata.{req_key} must be a non-empty string")

    return errors, warnings, btn_count


def main() -> int:
    if not PROFILES_DIR.exists():
        print(f"ERROR: {PROFILES_DIR} does not exist")
        return 1

    files = sorted(PROFILES_DIR.rglob("*.json"))
    if not files:
        print("ERROR: no .json profiles found under profiles/")
        return 1

    all_errors: list[str] = []
    all_warnings: list[str] = []

    for f in files:
        errs, warns, btn_count = validate_profile(f)
        all_errors.extend(errs)
        all_warnings.extend(warns)
        status = "FAIL" if errs else "OK"
        print(f"[{status}] {f.relative_to(ROOT_DIR)} ({btn_count} buttons, {f.stat().st_size} bytes)")

    for w in all_warnings:
        print(f"WARN: {w}")

    if all_errors:
        print("\nValidation errors:")
        for e in all_errors:
            print(f"  - {e}")
        return 1

    print(f"\nAll {len(files)} profile(s) passed validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
