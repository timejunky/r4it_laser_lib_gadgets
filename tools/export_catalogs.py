"""Export TypeForge and LaserMorph catalogs into the shared library JSON files."""

from __future__ import annotations

import json
import sys
from pathlib import Path

DEV = Path(r"F:\r4it\dev")
GADGETS_ROOT = DEV / "r4it_laser_lib_gadgets"
MATERIALS_ROOT = DEV / "r4it_laser_lib_materials"


def _add_src(folder: str) -> None:
    src = DEV / folder / "src"
    text = str(src)
    if text not in sys.path:
        sys.path.insert(0, text)


def _jsonable(value: object) -> object:
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    return value


def export_gadgets() -> dict:
    _add_src("r4it_type_forge")
    _add_src("4it_laser_morph_py")
    from laserfont_analyzer.plugins.laser_calculation.devices import SupportedGadgetLibrary
    from lasermorph.devices import DEFAULT_DEVICES

    merged: dict[str, dict] = {}
    for gadget in SupportedGadgetLibrary._DEFAULT_GADGETS:
        merged[gadget.identifier] = {
            "identifier": gadget.identifier,
            "name": gadget.name,
            "vendor": gadget.vendor,
            "controller": gadget.controller,
            "notes": gadget.notes or "",
            "bed_width_mm": None,
            "bed_height_mm": None,
            "sources": ["typeforge"],
            "modules": [
                {
                    "module_id": module.module_id,
                    "name": module.name,
                    "laser_type": module.laser_type,
                    "wavelength_nm": module.wavelength_nm,
                    "power_watts": module.power_watts,
                    "notes": module.notes or "",
                    "is_default": bool(module.is_default),
                    "spot_size_mm": module.spot_size_mm,
                    "haz_factor": module.haz_factor,
                    "parameters": list(module.parameters),
                }
                for module in gadget.modules
            ],
        }
    for device in DEFAULT_DEVICES:
        row = merged.get(device.identifier)
        morph_modules = [
            {
                "module_id": module.module_id,
                "name": module.name,
                "laser_type": module.laser_type,
                "wavelength_nm": module.wavelength_nm,
                "power_watts": module.power_watts,
                "notes": module.notes or "",
                "is_default": bool(module.is_default),
                "spot_size_mm": module.spot_size_mm,
                "haz_factor": module.haz_factor,
                "parameters": list(module.parameters),
                "profile_id": module.profile_id,
            }
            for module in device.modules
        ]
        if row is None:
            merged[device.identifier] = {
                "identifier": device.identifier,
                "name": device.name,
                "vendor": device.vendor,
                "controller": device.controller,
                "notes": device.notes or "",
                "bed_width_mm": device.bed_width_mm,
                "bed_height_mm": device.bed_height_mm,
                "sources": ["lasermorph"],
                "modules": morph_modules,
            }
            continue
        row["bed_width_mm"] = device.bed_width_mm
        row["bed_height_mm"] = device.bed_height_mm
        if "lasermorph" not in row["sources"]:
            row["sources"].append("lasermorph")
        known = {module["module_id"] for module in row["modules"]}
        known_names = {module["name"] for module in row["modules"]}
        for module in morph_modules:
            if module["module_id"] in known or module["name"] in known_names:
                continue
            row["modules"].append(module)
    gadgets = [merged[key] for key in sorted(merged)]
    return {
        "schema": "r4it.laser_lib_gadgets.v1",
        "gadgets": gadgets,
    }


def export_materials() -> dict:
    _add_src("r4it_type_forge")
    _add_src("4it_laser_morph_py")
    from laserfont_analyzer.plugins.laser_calculation.materials import _MATERIAL_SPECS
    from lasermorph.catalog import STOCKS

    merged: dict[str, dict] = {}
    for entry in _MATERIAL_SPECS:
        name = str(entry["name"])
        key = name.casefold()
        merged[key] = {
            "name": name,
            "label": name,
            "sources": ["typeforge"],
            "typeforge": _jsonable(dict(entry)),
            "lasermorph": None,
        }
    for stock in STOCKS:
        key = stock.label.casefold()
        morph = {
            "name": stock.name,
            "label": stock.label,
            "process": stock.process,
            "notes": stock.notes,
            "profiles": list(stock.profiles),
            "thickness_mm": stock.thickness_mm,
            "is_plywood": stock.is_plywood,
            "max_relief_mm": stock.max_relief_mm,
        }
        row = merged.get(key)
        if row is None:
            merged[key] = {
                "name": stock.name,
                "label": stock.label,
                "sources": ["lasermorph"],
                "typeforge": None,
                "lasermorph": morph,
            }
            continue
        row["lasermorph"] = morph
        if "lasermorph" not in row["sources"]:
            row["sources"].append("lasermorph")
    materials = [merged[key] for key in sorted(merged)]
    return {
        "schema": "r4it.laser_lib_materials.v1",
        "materials": materials,
    }


def main() -> None:
    gadgets = export_gadgets()
    materials = export_materials()
    gadgets_path = GADGETS_ROOT / "data" / "gadgets.json"
    materials_path = MATERIALS_ROOT / "data" / "materials.json"
    gadgets_path.parent.mkdir(parents=True, exist_ok=True)
    materials_path.parent.mkdir(parents=True, exist_ok=True)
    gadgets_path.write_text(json.dumps(gadgets, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    materials_path.write_text(json.dumps(materials, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"gadgets={len(gadgets['gadgets'])} path={gadgets_path}")
    print(f"materials={len(materials['materials'])} path={materials_path}")


if __name__ == "__main__":
    main()
