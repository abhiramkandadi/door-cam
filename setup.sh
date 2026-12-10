#!/bin/bash
# Mac/Linux setup: makes .venv, installs packages, downloads the face models.
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python get_models.py
echo
echo "Done."
