#!/usr/bin/env bash
# build.sh (Save this file next to your manage.py)

# Install requirements
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --no-input