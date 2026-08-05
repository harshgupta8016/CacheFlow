import sys,subprocess,os

if sys.argv[1:]==["init"]:
    subprocess.run(["bash",os.path.abspath("scripts/setup.sh")],check=True)
