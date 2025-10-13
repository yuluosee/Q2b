#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# 1. Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# 2. Activate the virtual environment
source venv/bin/activate

# 3. Install/update dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# 4. Set Flask environment variables
export FLASK_APP=app.py
export FLASK_ENV=development

# 5. Run Flask app
echo "Starting Flask app..."
flask run --host=0.0.0.0 --port=5000
