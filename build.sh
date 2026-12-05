#!/usr/bin/env bash
set -o errexit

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
