#!/usr/bin/env bash
# Create the local-only settings (random database password) and start DHIS2.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -f dhis.conf ]; then
  pw=$(openssl rand -hex 16)
  printf 'DB_PASSWORD=%s\n' "$pw" > .env
  cat > dhis.conf <<CONF
connection.dialect = org.hibernate.dialect.PostgreSQLDialect
connection.driver_class = org.postgresql.Driver
connection.url = jdbc:postgresql://db:5432/dhis2
connection.username = dhis
connection.password = $pw
CONF
  chmod 600 .env dhis.conf
fi

docker compose up -d
echo "DHIS2 is starting. The first start takes a few minutes: http://localhost:8080"
