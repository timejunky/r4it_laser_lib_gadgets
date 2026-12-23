"""Validate the shared gadget and material catalogs."""

from __future__ import annotations

import sys
from pathlib import Path

DEV = Path(r"F:\r4it\dev")


def _add_src(folder: str) -> None:
    src = DEV / folder / "src"
    text = str(src)
    if text not in sys.path:
        sys.path.insert(0, text)


def main() -> None:
    _add_src("r4it_laser_lib_gadgets")
    _add_src("r4it_laser_lib_materials")
    from laser_lib_gadgets import load_gadgets, load_module_profiles
    from laser_lib_materials import load_materials

    gadgets = load_gadgets()
    materials = load_materials()
    profiles = load_module_profiles()
    if len(gadgets) != 37:
        raise SystemExit(f"expected 37 gadgets, got {len(gadgets)}")
    if len(materials) != 42:
        raise SystemExit(f"expected 42 materials, got {len(materials)}")
    if len(profiles) != 7:
        raise SystemExit(f"expected 7 module profiles, got {len(profiles)}")
    missing_physical = [row.get("name") for row in materials if not isinstance(row.get("physical"), dict)]
    if missing_physical:
        raise SystemExit(f"materials missing physical block: {missing_physical}")
    print(f"gadgets={len(gadgets)}")
    print(f"materials={len(materials)}")
    print(f"module_profiles={len(profiles)}")


if __name__ == "__main__":
    main()
