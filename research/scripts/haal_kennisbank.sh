#!/usr/bin/env sh
# Haalt de nieuwste kennisbank (branch kennisbank-data) op naar ./kennisbank.
# Gebruik vanuit de repo-root: sh research/scripts/haal_kennisbank.sh
set -e
cd "$(git rev-parse --show-toplevel)"
if [ -d kennisbank/.git ]; then
  git -C kennisbank fetch --quiet --depth 1 origin kennisbank-data
  git -C kennisbank reset --quiet --hard FETCH_HEAD
else
  git clone --quiet --depth 1 --branch kennisbank-data "$(git remote get-url origin)" kennisbank
fi
grep -m1 "^Stand" kennisbank/CHANGES.md || true
