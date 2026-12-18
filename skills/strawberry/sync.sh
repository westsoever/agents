#!/bin/zsh
# Sync the Strawberry companion skills with Strawberry. Pass --check to only report.
# zsh calls `strawberry` because Strawberry asks once per calling program: zsh is already
# allowed, while Python (unverifiable, "Allow Once" only) would ask on every run.
set -eu -o pipefail
strawberry companions --json | python3 "${0:A:h}/sync.py" "$@"
