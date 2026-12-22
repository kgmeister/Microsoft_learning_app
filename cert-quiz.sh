#!/bin/sh
# Runs Cert Quiz from this clone. Needs Python 3.10+; no packages.
exec python3 "$(cd "$(dirname "$0")" && pwd)/src/app.py" "$@"
