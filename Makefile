PYTHON := .venv/bin/python

.PHONY: setup check run
setup:
	python3 -m venv .venv
	$(PYTHON) -m pip install -r requirements.lock

check:
	$(PYTHON) -m ruff check .
	$(PYTHON) -m ruff format --check .
	$(PYTHON) -m pytest -q

run:
	$(PYTHON) -m uvicorn agenda.api:app --host 127.0.0.1 --port 8000
