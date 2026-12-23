from laser_lib_gadgets import catalog_path, load_gadgets


def test_gadgets_catalog_contains_snapmaker() -> None:
    gadgets = {row["identifier"]: row for row in load_gadgets()}
    device = gadgets["snapmaker_a350t"]
    names = [module["name"] for module in device["modules"]]
    assert "40 W Diode" in names
    assert device["bed_width_mm"] == 320.0


def test_gadgets_catalog_is_the_shared_source() -> None:
    gadgets = load_gadgets()
    identifiers = [row["identifier"] for row in gadgets]
    assert catalog_path().name == "gadgets.json"
    assert len(gadgets) == 37
    assert len(set(identifiers)) == 37
    for row in gadgets:
        assert row["identifier"]
        assert row["name"]
        assert row["modules"]
        module_ids = [module["module_id"] for module in row["modules"]]
        assert all(module_ids)
        assert len(set(module_ids)) == len(module_ids)
