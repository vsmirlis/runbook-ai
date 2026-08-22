.PHONY: install dev check test build
install:
	python -m venv api/.venv
	api/.venv/bin/pip install -e 'api[dev]'
	npm install --prefix web

dev:
	@echo "Run API: api/.venv/bin/uvicorn app.main:app --app-dir api --port 4500"
	@echo "Run web: npm run dev --prefix web"

test:
	api/.venv/bin/pytest api/tests
	npm test --prefix web

build:
	npm run build --prefix web

check:
	api/.venv/bin/ruff check api/app api/tests
	api/.venv/bin/pytest api/tests
	npm run lint --prefix web
	npm test --prefix web
	npm run build --prefix web
