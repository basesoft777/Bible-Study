#!/bin/bash
# futtat a WSL-ben, rootként
export PARDES_DB=/home/basesoft/pardes/pardes.db PYTHONDONTWRITEBYTECODE=1
PY=/home/basesoft/pardes/eszkozok/olvaso_szerver/.venv/bin/python
exec $PY /mnt/e/Claude/Bible-Study/olvaso-meres-e3d00c/eszkozok/olvaso_szerver/meres/lassusag_meres.py "$@"
