import os
import sys

TOKEN = os.path.join(os.path.dirname(__file__), "token.json")

if not os.path.exists(TOKEN) and sys.argv[1:2] != ["init"]:
    raise RuntimeError(
        "Axiom not initialised.\n"
        "Run: python -m axiom init"
    )