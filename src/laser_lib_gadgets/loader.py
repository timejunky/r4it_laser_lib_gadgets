"""Load the consolidated gadget catalog."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

SCHEMA = "r4it.laser_lib_gadgets.v1"


def catalog_path() -> Path:
    """Return the gadgets JSON path from env, freeze bundle, or this repository."""

    env = os.environ.get("R4IT_LASER_LIB_GADGETS", "").strip()
    if env:
        path = Path(env)
        if path.is_file():
            return path
        nested = path / "data" / "gadgets.json"
        if nested.is_file():
            return nested
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        frozen = Path(meipass) / "r4it_laser_lib_gadgets" / "data" / "gadgets.json"
        if frozen.is_file():
            return frozen
    here = Path(__file__).resolve()
    library_root = here.parents[2]
    candidate = library_root / "data" / "gadgets.json"
    if candidate.is_file():
        return candidate
    for parent in here.parents:
        nested = parent / "r4it_laser_lib_gadgets" / "data" / "gadgets.json"
        if nested.is_file():
            return nested
    raise FileNotFoundError("r4it_laser_lib_gadgets data/gadgets.json")


def load_catalog() -> dict[str, Any]:
    """Return the gadgets catalog payload."""

    payload = json.loads(catalog_path().read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("gadgets.json must be an object")
    return payload


def load_gadgets() -> list[dict[str, Any]]:
    """Return gadget rows from the shared catalog."""

    gadgets = load_catalog().get("gadgets", [])
    if not isinstance(gadgets, list):
        raise ValueError("gadgets.json gadgets must be a list")
    return gadgets


def load_module_profiles() -> list[dict[str, Any]]:
    """Return shared module class profiles."""

    profiles = load_catalog().get("module_profiles", [])
    if not isinstance(profiles, list):
        raise ValueError("gadgets.json module_profiles must be a list")
    return profiles
