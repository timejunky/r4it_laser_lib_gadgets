"""Shared laser gadget catalog for TypeForge, LaserMorph, and LazyLaserBrain."""

from .loader import catalog_path, load_gadgets, load_module_profiles
from .profiles import module_capability, module_profiles, resolve_profile_id

__all__ = [
    "catalog_path",
    "load_gadgets",
    "load_module_profiles",
    "module_capability",
    "module_profiles",
    "resolve_profile_id",
]
