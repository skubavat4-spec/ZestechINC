#!/bin/bash
set -o errexit

python3 -m pip install --break-system-packages -r requirements.txt
python3 manage.py migrate --no-input
python3 manage.py seed_data
python3 manage.py collectstatic --no-input
