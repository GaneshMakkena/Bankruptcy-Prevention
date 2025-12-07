#!/bin/bash

# Bankruptcy Prevention App Launcher
echo "🏦 Starting Bankruptcy Prevention System..."

# Check if virtual environment exists
if [ ! -d "env" ] && [ ! -d "bankruptcy_env" ]; then
    echo "⚠️  Virtual environment not found. Creating one..."
    python3 -m venv env
    source env/bin/activate
    pip install -r requirements.txt
else
    # Activate existing environment
    if [ -d "env" ]; then
        source env/bin/activate
    else
        source bankruptcy_env/bin/activate
    fi
fi

# Run Streamlit app
echo "✅ Launching Streamlit app..."
streamlit run app/app.py

# Deactivate on exit
deactivate
