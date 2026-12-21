import subprocess, sys

def test_selftest():
    r = subprocess.run([sys.executable, "cost_diff.py", "--selftest"], capture_output=True, text=True)
    assert r.returncode == 0 and "selftest ok" in r.stdout
