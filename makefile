.PHONY: setup install dev run test lint

setup:
	uv sync

install:
	uv sync --mode install

dev:
	uv run uvicorn src.interview_pro.main:app --reload

run:
	uv run uvicorn src.interview_pro.main:app --host 0.0.0.0 --port 8000

test:
	uv run pytest src/interview_pro/tests
	
lint:
	uv run ruff src/interview_pro
