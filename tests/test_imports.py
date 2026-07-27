import importlib.util
from pathlib import Path


def test_main_imports_core_modules():
    root = Path(__file__).resolve().parent.parent
    assert (root / "main.py").exists()

    import sys

    sys.path.insert(0, str(root))
    for module_name in ["core.claude", "core.cli_chat", "core.cli"]:
        assert importlib.util.find_spec(module_name) is not None, module_name
