from laser_lib_gadgets import catalog_path, load_gadgets, load_module_profiles, module_capability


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


def test_module_profiles_are_the_shared_laser_physics() -> None:
    profiles = {row["profile_id"]: row for row in load_module_profiles()}
    assert set(profiles) == {
        "diode_450",
        "ir_1064",
        "co2_10600",
        "fiber_1064",
        "mopa_1064",
        "uv_355",
        "green_532",
    }
    assert profiles["uv_355"]["spot_size_mm"] == 0.015
    assert "q_pulse" in profiles["mopa_1064"]["parameters"]
    spot, haz, parameters = module_capability("Diode", 450.0)
    assert spot == 0.08
    assert haz == 1.0
    assert parameters == ("power", "speed", "interval")
