#!/usr/bin/env bash
set -o errexit
set -o pipefail

if [ -z "${DATABASE_URL:-}" ]; then
  echo "Error: DATABASE_URL is unset. Link a PostgreSQL database or export DATABASE_URL before running build.sh." >&2
  exit 1
fi

pip install -r server/requirements/prod.txt
python server/manage.py collectstatic --noinput
python server/manage.py migrate --noinput
python server/manage.py createcachetable

if [ -n "${ADMIN_BOOTSTRAP_PASSWORD:-}" ]; then
  python server/manage.py bootstrap_admin
fi

if [ "${DEMO_MODE,,}" = "true" ] && [ "${SEED_DEMO_ON_DEPLOY,,}" = "true" ]; then
  python server/manage.py seed_demo_data
fi
