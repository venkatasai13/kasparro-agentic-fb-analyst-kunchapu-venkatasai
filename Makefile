install:
    python -m venv venv
    venv\Scripts\pip install -r requirements.txt

run:
    python run.py "Analyze ROAS drop"

test:
    pytest
