install:
	@poetry lock && poetry install --no-root


format:
	@ruff format --preview

lint:
	@ruff check --preview --fix