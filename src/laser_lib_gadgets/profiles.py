"""Shared laser module class profiles."""

from __future__ import annotations

from typing import Any

from .loader import load_module_profiles

_PROFILE_RULES = (
    ("uv_355", lambda kind, wavelength: "uv" in kind or wavelength <= 380.0),
    ("mopa_1064", lambda kind, _wavelength: "mopa" in kind),
    ("green_532", lambda kind, wavelength: "green" in kind or abs(wavelength - 532.0) < 40.0),
    (
        "ir_1064",
        lambda kind, wavelength: "ir" in kind
        or ("diode" in kind and 700.0 <= wavelength < 2000.0),
    ),
    (
        "fiber_1064",
        lambda kind, wavelength: "fiber" in kind or ("galvo" in kind and wavelength < 2000.0),
    ),
    ("co2_10600", lambda kind, wavelength: "co2" in kind or wavelength > 9000.0),
)


def resolve_profile_id(laser_type: str, wavelength_nm: float) -> str:
    """Map a module type and wavelength to a shared profile id."""

    kind = (laser_type or "").lower()
    wavelength = float(wavelength_nm or 0.0)
    for profile_id, matches in _PROFILE_RULES:
        if matches(kind, wavelength):
            return profile_id
    return "diode_450"


def module_profiles() -> dict[str, dict[str, Any]]:
    """Return module class profiles keyed by profile id."""

    return {str(row["profile_id"]): row for row in load_module_profiles()}


def module_capability(
    laser_type: str, wavelength_nm: float
) -> tuple[float, float, tuple[str, ...]]:
    """Return spot, heat-affected zone, and parameter names for one module class."""

    profile_id = resolve_profile_id(laser_type, wavelength_nm)
    profiles = module_profiles()
    row = profiles.get(profile_id) or profiles["diode_450"]
    spot = float(row["spot_size_mm"])
    if profile_id == "co2_10600" and "galvo" in (laser_type or "").lower():
        spot = 0.08
    parameters = tuple(str(item) for item in row.get("parameters") or ())
    return spot, float(row["haz_factor"]), parameters
