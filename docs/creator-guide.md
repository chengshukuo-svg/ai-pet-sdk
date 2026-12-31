# Creator Guide

1. Copy `templates/starter-pet-minimal/` into a new `snake_case` folder (`^[a-z0-9_]+$`).
2. Prepare a `2048x2048` RGBA PNG sprite sheet arranged as a `4x4` grid (`512x512` per cell, coordinates `0..3`).
3. Ensure every expression state key uses lowercase `snake_case` and no two states share the same `(col, row)`.
4. Run `python tools/pet-validator/validate.py <path-to-pet.json>` and verify `[PASS]`.
