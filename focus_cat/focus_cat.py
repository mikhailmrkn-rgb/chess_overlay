"""Starts Focus Cat. Run:  python focus_cat.py   (or build the .exe with "Build EXE.bat")."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from focuscat.app import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
