#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [ ! -f .env ]; then
  password="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
  printf 'POSTGRES_PASSWORD=%s\n' "$password" > .env
  chmod 600 .env
fi
