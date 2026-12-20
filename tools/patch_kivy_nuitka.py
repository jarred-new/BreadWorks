from importlib.util import find_spec
from pathlib import Path


def patch_kivy_init(source_path):
    source_path = Path(source_path)
    source = source_path.read_text(encoding="utf-8")
    old = (
        "        module_spec = importer.find_spec(modname)\n"
        "        mod = importlib.util.module_from_spec(module_spec)"
    )
    new = (
        "        module_spec = importer.find_spec(modname)\n"
        "        if module_spec is None:\n"
        "            continue\n"
        "        mod = importlib.util.module_from_spec(module_spec)"
    )
    if old not in source:
        raise RuntimeError(
            "The expected Kivy dependency-discovery code was not found"
        )
    source_path.write_text(source.replace(old, new, 1), encoding="utf-8")


if __name__ == "__main__":
    kivy_spec = find_spec("kivy")
    if kivy_spec is None or kivy_spec.origin is None:
        raise RuntimeError("The installed Kivy package could not be located")
    patch_kivy_init(Path(kivy_spec.origin))
