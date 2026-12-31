# AI Pet SDK

Official open-source **JSON Schema contracts**, **4-layer package validator**, **minimal starter template**, and **privacy specifications** for the cross-platform AI Pet Assistant.

* **Live Web Studio & Privacy Policy**: https://ai-pet-web-aaeaf.web.app
* **License**: MIT License (applies strictly to code, schemas, tools, docs, and minimal placeholder assets)

---

## Repository Structure

```text
ai-pet-sdk/
├── .github/workflows/validate-schema.yml   # Automated 4-layer CI validation
├── specs/
│   ├── pet.schema.json                     # JSON Schema (Draft 2020-12)
│   └── local-bridge-protocol.md            # Loopback-only (127.0.0.1) IPC rules
├── templates/
│   └── starter-pet-minimal/                # Minimal 2048x2048 4x4 RGBA PNG template
├── tools/pet-validator/
│   ├── requirements.txt
│   └── validate.py                         # Schema + fallback + grid + PNG dimension check
├── examples/custom-action-plugin/          # Sample assistant action plugin
└── docs/
    ├── creator-guide.md
    └── privacy-architecture.md
```

---

## Quick Start

1. Install validator dependencies:
   ```bash
   pip install -r tools/pet-validator/requirements.txt
   ```
2. Validate the starter pet package (or your custom `pet.json`):
   ```bash
   python tools/pet-validator/validate.py templates/starter-pet-minimal/pet.json
   ```
3. Expected output:
   ```text
   [PASS] .../templates/starter-pet-minimal/pet.json passed all 4 validation layers (2048x2048 PNG)
   ```
