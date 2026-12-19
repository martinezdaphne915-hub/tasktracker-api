.PHONY: help install run test lint format build clean

PY := .venv/bin/python
PIP := .venv/bin/pip

help: ## show available commands
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

install: ## create venv and install runtime + dev dependencies
	test -d .venv || python3.12 -m venv .venv
	$(PIP) install --quiet -r requirements.txt -r requirements-dev.txt

run: ## start the development server
	.venv/bin/flask --app app run --debug

test: ## run the test suite
	$(PY) -m pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=80

lint: ## run static checks
	.venv/bin/ruff check app tests && .venv/bin/black --check app tests

format: ## format and fix Python files
	.venv/bin/black app tests && .venv/bin/ruff check --fix app tests

clean: ## remove virtual environment and caches
	rm -rf .venv .pytest_cache .ruff_cache **/__pycache__

build: lint test ## run quality checks and build the wheel
	$(PY) -m build
