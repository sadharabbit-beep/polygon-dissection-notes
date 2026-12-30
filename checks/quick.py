"""Quick checks only. Run from any working directory. No network or compiler."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for command in ("examples/verify.py 2","checks/bounds.py","notes/Pentagon-third-layer.py --check",
                    "checks/six-contacts/check_contacts.py","notes/pentagon_ring.py","notes/lucas.py"):
        print("Running", command, flush=True)
        subprocess.run([sys.executable, "-X", "utf8", "-B", *command.split()], cwd=ROOT, check=True)
    print("PASS: quick checks only. See VERIFY.md for the full classification check.")
