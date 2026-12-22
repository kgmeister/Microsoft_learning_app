import json, shutil, subprocess, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
for p in ("src", "scripts"): sys.path.insert(0, str(ROOT / p))
