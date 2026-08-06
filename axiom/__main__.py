import os, subprocess, sys

if sys.argv[1:] == ["init"]:
  p = os.path.abspath("scripts/setup.sh")
  subprocess.run(["bash", f"/mnt/{p[0].lower()}{p[2:].replace(os.sep, '/')}" if p[1:2] == ":" else p],check=True,)
