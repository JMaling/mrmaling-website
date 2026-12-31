#!/usr/bin/env bash
# Tests the database access rules on a throwaway local Postgres.
# Needs Postgres installed. Touches nothing hosted.
set -euo pipefail
cd "$(dirname "$0")/.."
bin=$(pg_config --bindir 2>/dev/null || ls -d /usr/lib/postgresql/*/bin | tail -1)
[ -x "$bin/initdb" ] || bin=$(ls -d /usr/lib/postgresql/*/bin | tail -1)
dir=$(mktemp -d)
as=(); if [ "$(id -u)" = 0 ]; then chown postgres "$dir"; as=(runuser -u postgres --); fi
trap '"${as[@]}" "$bin/pg_ctl" -D "$dir/db" -m immediate stop >/dev/null 2>&1 || true; rm -rf "$dir"' EXIT
"${as[@]}" "$bin/initdb" -D "$dir/db" -A trust -U postgres >/dev/null
"${as[@]}" "$bin/pg_ctl" -D "$dir/db" -o "-k $dir -c listen_addresses=''" -l "$dir/log" -w start >/dev/null
run() { psql -h "$dir" -U postgres -v ON_ERROR_STOP=1 -qAt "$@"; }
run -f supabase/tests/stub.sql
for f in supabase/migrations/*.sql; do run -f "$f"; done
run -f supabase/tests/access.sql 2>&1 | grep -E 'ok:|FAILED|ERROR'
echo "Database access tests passed."
