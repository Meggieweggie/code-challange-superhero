#!/bin/bash

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt

export FLASK_APP=app.py
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

python seed.py

echo "Done! Activate venv and run python app.py"