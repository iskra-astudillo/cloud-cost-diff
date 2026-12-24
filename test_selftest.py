import importlib.util, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "cost_diff.py")
spec = importlib.util.spec_from_file_location("tool", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_selftest():
    r = subprocess.run([sys.executable, TOOL, "--selftest"], capture_output=True, text=True)
    assert r.returncode == 0 and "selftest ok" in r.stdout


def test_help():
    r = subprocess.run([sys.executable, TOOL, "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage:" in r.stdout
