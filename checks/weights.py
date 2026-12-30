"""Check the rational weight certificates. The optional --reuse option includes
the C++ cut checks on a trusted directory of previously generated balls.
For generation from scratch, see the three READMEs in weights/.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reuse", type=Path)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    if args.reuse:
        args.reuse = args.reuse.resolve()
        if not all((args.reuse/f"{c}{r}.bin").is_file() for c in "ABCDEF" for r in [3,5]):
            parser.error("expected A3.bin, A5.bin through F3.bin, F5.bin")
    root = Path(__file__).resolve().parents[1] / "weights"
    checks = {
        "shared": ["must.py", "certify.py 18", "verify.py"],
        "mod7": ["must.py", "modulus_lower.py", "verify.py", "old.py --cert old.cert"],
        "DF": ["obstruction.py", "separate.py", "verify.py"],
    }
    with TemporaryDirectory() as temp:
        for name, commands in checks.items():
            directory = Path(temp) / name
            shutil.copytree(root / name, directory)
            if args.reuse:
                for target in ["rows", "checker"]:
                    if os.name == "nt":
                        compile_cmd = ["cl", "/nologo", "/O2", "/std:c++17", "/EHsc", "/DNOMINMAX", "/openmp", target+".cpp"]
                    else:
                        compile_cmd = [os.getenv("CXX", "g++"), "-O3", "-std=c++17", "-fopenmp", target+".cpp", "-o", target]
                    subprocess.run(compile_cmd, cwd=directory, check=True)
            for command in commands:
                print(name, command, flush=True)
                extra = []
                # shared/verify == mod7/old, mod7/verify == DF/verify.
                # Run each of the three cut checks just once.
                if args.reuse and ((name in ("shared","mod7") and command=="verify.py")
                                   or (name=="DF" and command=="separate.py")):
                    extra = ["--full","--reuse",str(args.reuse),"--jobs",str(args.jobs)]
                subprocess.run([sys.executable, "-B", *command.split(), *extra], cwd=directory, check=True)
    print("PASS: weights and cuts on reused balls" if args.reuse else
          "PASS: local arithmetic and compression only. Cut checks are separate.")

if __name__ == "__main__":
    main()
