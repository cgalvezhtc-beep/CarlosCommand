"""
Wrapper to launch CGapp.py via streamlit.
Run with:  python run_app.py
"""
import sys
import os
import importlib

# Explicitly add the user site-packages path where pip --user installs packages.
_user_packages = r"C:\Users\cgalv\AppData\Roaming\Python\Python313\site-packages"
if _user_packages not in sys.path:
    sys.path.insert(0, _user_packages)

# Invalidate the importlib finder caches so the newly-added path is picked up.
importlib.invalidate_caches()

# Change to project directory so relative paths in CGapp.py resolve correctly.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Invoke streamlit the same way its CLI does it.
sys.argv = [
    "streamlit",
    "run",
    "CGapp.py",
    "--server.port=8501",
    "--server.headless=true",
]

from streamlit.web import cli as stcli
sys.exit(stcli.main())
