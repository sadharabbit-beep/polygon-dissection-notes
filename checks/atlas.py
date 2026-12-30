"""Build one local submission for the polygon dissection atlas. No network access.
Use --write after checking the preview. Existing polygon.json files are protected.
"""
from argparse import ArgumentParser
from datetime import date
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://github.com/1337isnot1337/pentagon-dissection/blob/07c81cb6766727b7646cdd8455f4b54f67afec15/"

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="public GitHub OWNER/REPOSITORY")
    parser.add_argument("--by", required=True, help="public byline of your choice")
    parser.add_argument("--ref", required=True, help="commit hash for the evidence (40 hex digits)")
    parser.add_argument("--open", action="store_true", help="explicitly welcome collaboration")
    parser.add_argument("--date", type=date.fromisoformat, default=date.today())
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    author = args.by.strip()
    if not (1 <= len(author.encode("utf-16-le"))//2 <= 100 and author.isprintable()):
        parser.error("use a printable, single-line byline of 1 to 100 characters")
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}/[a-zA-Z0-9_.-]{1,100}",args.repo) or args.repo.split("/")[1] in (".",".."):
        parser.error("supply a GitHub owner/name, without a URL prefix")
    if not re.fullmatch(r"[0-9a-fA-F]{40}",args.ref):
        parser.error("use the full commit hash for the release containing the evidence")
    record = {
        "case": [5,4],
        "by": author,
        "date": args.date.isoformat(),
        "state": "result",
        "open": args.open,
        "note": ("Three exact outward pivots in the fixed 144-degree rotation and reflection model. "
                 "For t=(sqrt(5)-1)/2 the distances are (3+t)/20, (10+7t)/76 and (5+3t)/36. "
                 "The smallest example has 4809 convex cells per copy. "
                 "These certificates require no general classification or optimality claim. "
                 "AI-assisted research and verification with OpenAI Codex."),
        "evidence": f"https://github.com/{args.repo}/blob/{args.ref}/examples/README.md",
        "based_on": [BASE+"Centers.md",BASE+"Radii.md",
                     "https://github.com/dtq1997/polygon-dissection/tree/0202e54d3210b34e987e9f8f54eed7ef2aed4c33"]
    }
    payload = json.dumps([record], ensure_ascii=False, indent=2)+"\n"
    if args.write:
        path = ROOT/"polygon.json"
        try:
            with path.open("x",encoding="utf-8",newline="\n") as stream:
                stream.write(payload)
        except FileExistsError:
            parser.error("polygon.json exists. Review and merge records manually.")
    sys.stdout.buffer.write(payload.encode("utf-8"))

if __name__=="__main__":
    main()
