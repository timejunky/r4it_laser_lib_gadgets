# r4it_laser_lib_gadgets

Shared laser gadget and module catalog. TypeForge, LaserMorph, and LazyLaserBrain embed this repository as a git submodule.

The catalog lives in `data/gadgets.json`. Consumers read gadgets through `laser_lib_gadgets.load_gadgets()` and module class physics through `laser_lib_gadgets.module_capability()`.

Install the library as a git submodule in the consumer project root:

```
git submodule update --init --recursive
```

The checkout belongs at `<project>/r4it_laser_lib_gadgets`. A shipped Setup always includes this library. If the submodule is missing, the consumer reports once that full functionality is not available and does not load a bundled fallback catalog.
