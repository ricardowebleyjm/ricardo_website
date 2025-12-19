#!/bin/sh
set -e

echo "Starting Django container..."

# if [ "$DB_HOST" ]; then
#   echo "Waiting for database..."
#   while ! nc -z "$DB_HOST" "${DB_PORT:-5432}"; do
#     sleep 1
#   done
# fi

# Django setup
python manage.py migrate --noinput
python manage.py collectstatic --noinput || true

# Start Gunicorn
exec gunicorn ricardo_website.wsgi:application \
  --bind 0.0.0.0:8000 \
  --workers 3 \
  --threads 2 \
  --timeout 60 \
  --access-logfile - \
  --error-logfile -
