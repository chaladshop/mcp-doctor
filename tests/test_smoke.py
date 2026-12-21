import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
r1 = subprocess.run([sys.executable, str(ROOT / "mcp_doctor.py"), "audit-repo", str(ROOT), "--min-score", "80"], capture_output=True, text=True)
assert r1.returncode == 0, r1.stdout + r1.stderr
d1 = json.loads(r1.stdout)
assert d1["readiness_score"] >= 80 and not d1["secret_leaks"]
r2 = subprocess.run([sys.executable, str(ROOT / "mcp_doctor.py"), "probe-stdio", f"{sys.executable} {ROOT / 'mcp_doctor.py'} mcp"], capture_output=True, text=True)
assert r2.returncode == 0, r2.stdout + r2.stderr
d2 = json.loads(r2.stdout)
assert d2["ok"] and d2["tool_count"] == 2
print("mcp-doctor smoke ok (2 tests)")
