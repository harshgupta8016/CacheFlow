import sys, subprocess, os

if sys.argv[1:] == ["init"]:
    p = os.path.abspath("scripts/setup.sh")
    p = "/mnt/" + p[0].lower() + p[2:].replace("\\", "/")
    subprocess.run(["bash", p], check=True)