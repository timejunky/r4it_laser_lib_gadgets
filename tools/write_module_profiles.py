"""Write shared module class profiles into gadgets.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "gadgets.json"

PROFILES = [
    {
        "profile_id": "diode_450",
        "wavelength_nm": 450.0,
        "spot_size_mm": 0.08,
        "haz_factor": 1.0,
        "parameters": ["power", "speed", "interval"],
    },
    {
        "profile_id": "ir_1064",
        "wavelength_nm": 1064.0,
        "spot_size_mm": 0.03,
        "haz_factor": 0.5,
        "parameters": ["power", "speed", "interval"],
    },
    {
        "profile_id": "co2_10600",
        "wavelength_nm": 10600.0,
        "spot_size_mm": 0.15,
        "haz_factor": 0.8,
        "parameters": ["power", "speed", "interval"],
    },
    {
        "profile_id": "fiber_1064",
        "wavelength_nm": 1064.0,
        "spot_size_mm": 0.03,
        "haz_factor": 0.5,
        "parameters": ["power", "speed", "freq", "interval"],
    },
    {
        "profile_id": "mopa_1064",
        "wavelength_nm": 1064.0,
        "spot_size_mm": 0.03,
        "haz_factor": 0.5,
        "parameters": ["power", "speed", "freq", "q_pulse", "interval"],
    },
    {
        "profile_id": "uv_355",
        "wavelength_nm": 355.0,
        "spot_size_mm": 0.015,
        "haz_factor": 0.1,
        "parameters": ["power", "speed", "freq", "q_pulse", "interval"],
    },
    {
        "profile_id": "green_532",
        "wavelength_nm": 532.0,
        "spot_size_mm": 0.02,
        "haz_factor": 0.35,
        "parameters": ["power", "speed", "freq", "interval"],
    },
]


def main() -> None:
    payload = json.loads(CATALOG.read_text(encoding="utf-8"))
    payload["module_profiles"] = PROFILES
    CATALOG.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"module_profiles={len(PROFILES)}")


if __name__ == "__main__":
    main()
