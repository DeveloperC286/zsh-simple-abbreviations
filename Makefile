.PHONY: default
default: compile

.PHONY: compile
compile:
	nix build .#zsh-simple-abbreviations

.PHONY: check-python-formatting
check-python-formatting:
	autopep8 --exit-code --diff --aggressive --aggressive --max-line-length 120 --recursive end-to-end-tests/

.PHONY: check-yaml-formatting
check-yaml-formatting:
	yamlfmt -verbose -lint -dstar .github/workflows/*

.PHONY: fix-python-formatting
fix-python-formatting:
	autopep8 --in-place --aggressive --aggressive --max-line-length 120 --recursive end-to-end-tests/

.PHONY: fix-yaml-formatting
fix-yaml-formatting:
	yamlfmt -verbose -dstar .github/workflows/*

.PHONY: check-zsh-linting
check-zsh-linting:
	zsh -n zsh-simple-abbreviations.zsh
	zsh -n src/zsh-simple-abbreviations
	zsh -n src/__zsh_simple_abbreviations_expand
	zsh -n src/__zsh_simple_abbreviations_insert_space

.PHONY: check-python-linting
check-python-linting:
	ruff check --line-length 120 end-to-end-tests/

.PHONY: fix-python-linting
fix-python-linting:
	ruff check --fix --line-length 120 end-to-end-tests/

.PHONY: check-github-actions-workflows-linting
check-github-actions-workflows-linting:
	actionlint -verbose -color

.PHONY: end-to-end-test
end-to-end-test: compile
	python3 end-to-end-tests/test_abbreviation_finding_ignores_arguments.py
	python3 end-to-end-tests/test_abbreviation_finding_ignores_environment_variables.py
	python3 end-to-end-tests/test_setting_abbreviation.py
	python3 end-to-end-tests/test_setting_abbreviation_after_unsetting_array.py
	python3 end-to-end-tests/test_unsetting_abbreviation.py
	python3 end-to-end-tests/test_no_space_does_not_expand_abbreviation.py
	python3 end-to-end-tests/test_no_abbreviations.py
	python3 end-to-end-tests/test_listing_abbreviations.py
	python3 end-to-end-tests/test_listing_abbreviations_is_shell_safe.py
