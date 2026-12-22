from laser_lib_gadgets import load_gadgets


def test_gadgets_catalog_contains_snapmaker() -> None:
    gadgets = {row["identifier"]: row for row in load_gadgets()}
    device = gadgets["snapmaker_a350t"]
    names = [module["name"] for module in device["modules"]]
    assert "40 W Diode" in names
    assert device["bed_width_mm"] == 320.0
