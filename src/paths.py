"""Where things live. The same code runs in four places:

  portable app   <folder>/app/ (this code)   <folder>/Question_banks/   <folder>/data/   <folder>/runtime/
  git clone      <repo>/src/   (this code)   <repo>/Question_banks/     <repo>/data/ (git-ignored)
  Android APK    this code + a bundled Question_banks/ (read-only); downloaded banks and settings go to app storage
"""
import os, sys
from pathlib import Path

ANDROID = os.environ.get("FLET_PLATFORM") == "android" or sys.platform == "android" or hasattr(sys, "getandroidapilevel")
APP_DIR = Path(__file__).resolve().parent
ROOT = APP_DIR.parent
WEB_DIR = APP_DIR / "web"
if ANDROID:
    DATA_DIR = Path(os.environ.get("FLET_APP_STORAGE_DATA") or APP_DIR.parent / "certquiz_data")
    BANKS_DIR = DATA_DIR / "Question_banks"                    # downloads
    BANK_ROOTS = [BANKS_DIR, APP_DIR / "Question_banks"]       # a newer download beats the bundled copy
else:
    DATA_DIR = Path(os.environ.get("CERTQUIZ_DATA") or ROOT / "data")
    BANKS_DIR = Path(os.environ.get("CERTQUIZ_BANKS") or ROOT / "Question_banks")
    BANK_ROOTS = [BANKS_DIR]
