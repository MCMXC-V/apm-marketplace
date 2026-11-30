# Marketplace developer commands. Every target is a thin wrapper around a
# script in scripts/, so the same checks run locally, in WSL/macOS/Linux and
# in GitHub Actions. On Windows without make, run the script shown in each
# target from Git Bash.

SHELL := bash
PY ?= $(shell command -v python3 >/dev/null 2>&1 && echo python3 || echo python)
BASE ?= origin/main

.DEFAULT_GOAL := help
.PHONY: help validate validate-pack marketplace-check test-install test-install-all \
        pack sync test scaffold-smoke boundaries changed check secrets yaml

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-20s %s\n", $$1, $$2}'

validate: ## YAML/JSON, secrets, every package, marketplace metadata and stale artifacts
	bash scripts/validate-all.sh

validate-pack: ## Validate one package: make validate-pack PACK=<package-name> [SUBMISSION=1]
	@test -n "$(PACK)" || { echo "Usage: make validate-pack PACK=<package-name>"; exit 2; }
	$(PY) scripts/validate_pack.py "$(PACK)" $(if $(SUBMISSION),--submission,)

marketplace-check: ## Marketplace metadata, APM checks and stale marketplace.json detection
	bash scripts/marketplace-check.sh

test-install: ## Install one package into clean consumers: make test-install PACK=<package-name>
	@test -n "$(PACK)" || { echo "Usage: make test-install PACK=<package-name>"; exit 2; }
	bash scripts/test-install.sh "$(PACK)"

test-install-all: ## Clean-consumer install test for every listed package
	@set -e; for d in packages/*/; do n=$$(basename "$$d"); [ "$$n" = _template ] && continue; bash scripts/test-install.sh "$$n"; done

sync: ## Register packages/ in apm.yml (apm marketplace package add|set|remove) and regenerate
	$(PY) scripts/sync_marketplace.py

pack: ## Regenerate .claude-plugin/marketplace.json with apm pack
	apm pack --offline

test: ## Unit tests for the repository scripts
	$(PY) -m unittest discover -s tests -v

scaffold-smoke: ## Scaffold a throwaway participant package in a temp copy, validate and install it
	bash scripts/scaffold-smoke.sh

boundaries: ## Package-boundary check against a base ref: make boundaries BASE=origin/main
	$(PY) scripts/check_boundaries.py --base "$(BASE)"

changed: ## List package directories changed against BASE
	$(PY) scripts/changed_packs.py --base "$(BASE)"

secrets: ## Secret scan only
	$(PY) scripts/scan_secrets.py

yaml: ## YAML/JSON parse check only
	$(PY) scripts/validate_yaml_json.py

check: validate test test-install-all scaffold-smoke ## Everything CI runs on main
