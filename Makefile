PYTHON ?= python3

.DEFAULT_GOAL := help

.PHONY: help lint fmt test test-unit test-integration build ci clean

help: ## Print available targets
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-18s %s\n", $$1, $$2}'

fmt: ## Format source code
	@if command -v ruff >/dev/null 2>&1; then ruff format scripts tests; else echo "fmt: ruff not installed, skipping"; fi

lint: ## Run linters and syntax checks
	$(PYTHON) -m py_compile scripts/check_skills_readme.py tests/test_check_skills_readme.py
	@if command -v ruff >/dev/null 2>&1; then ruff check scripts tests; fi

test-unit: ## Run unit tests
	$(PYTHON) -m unittest discover -s tests -v

test-integration: ## Verify skills/ matches README.md
	$(PYTHON) scripts/check_skills_readme.py

test: test-unit test-integration ## Run full test suite

build: ## Build project (no-op)
	@echo "build: nothing to compile"

ci: fmt lint test build ## Run full local CI pipeline

clean: ## Remove generated caches
	rm -rf __pycache__ scripts/__pycache__ tests/__pycache__ .pytest_cache
