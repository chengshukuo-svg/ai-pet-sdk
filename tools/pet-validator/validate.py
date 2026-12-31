#!/usr/bin/env python3
"""
AI Pet SDK — 4-Layer Pet Package Validator
1. Schema Compliance (JSON Schema Draft 2020-12)
2. Fallback Integrity (fallback_state exists in states)
3. Grid Uniqueness (no duplicate (col, row) coordinates)
4. Asset Existence & Size (PNG exists and matches columns*cell_w x rows*cell_h)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from PIL import Image


def validate_pet_package(pet_json_path: Path) -> int:
    repo_root = Path(__file__).resolve().parents[2]
    schema_path = repo_root / "specs" / "pet.schema.json"

    if not pet_json_path.exists():
        print(f"[FAIL] pet.json not found: {pet_json_path}")
        return 1

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)

    pet_data = json.loads(pet_json_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(pet_data), key=lambda e: list(e.path))
    if errors:
        for err in errors:
            loc = ".".join(str(p) for p in err.path) or "<root>"
            print(f"[FAIL] Schema error at '{loc}': {err.message}")
        return 1

    sprite = pet_data["sprite_sheet"]
    states = sprite["states"]
    fallback = sprite["fallback_state"]

    # Layer 2: Fallback Integrity
    if fallback not in states:
        print(f"[FAIL] fallback_state '{fallback}' is missing from sprite_sheet.states")
        return 1

    # Layer 3: Grid Uniqueness
    seen_coords: dict[tuple[int, int], str] = {}
    for state_name, coord in states.items():
        key = (coord["col"], coord["row"])
        if key in seen_coords:
            print(
                f"[FAIL] Duplicate grid coordinate {key} shared by "
                f"'{seen_coords[key]}' and '{state_name}'"
            )
            return 1
        seen_coords[key] = state_name

    # Layer 4: Asset Existence & Size
    asset_path = pet_json_path.parent / sprite["path"]
    if not asset_path.exists():
        print(f"[FAIL] Sprite sheet PNG not found: {asset_path}")
        return 1

    expected_w = sprite["grid"]["columns"] * sprite["cell_size_px"]["width"]
    expected_h = sprite["grid"]["rows"] * sprite["cell_size_px"]["height"]

    with Image.open(asset_path) as img:
        if img.format != "PNG":
            print(f"[FAIL] Asset must be PNG, got {img.format}")
            return 1
        if img.size != (expected_w, expected_h):
            print(
                f"[FAIL] Asset dimensions {img.size} do not match expected "
                f"({expected_w}, {expected_h})"
            )
            return 1

    print(f"[PASS] {pet_json_path} passed all 4 validation layers ({expected_w}x{expected_h} PNG)")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python tools/pet-validator/validate.py <path/to/pet.json>")
        sys.exit(2)
    sys.exit(validate_pet_package(Path(sys.argv[1]).resolve()))
