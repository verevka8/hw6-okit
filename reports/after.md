# Фактическая часть отчета

## Black

`python -m black --check --diff src`

Код возврата **0**

    All done! ✨ 🍰 ✨
    11 files would be left unchanged.

## Flake8

`python -m flake8 --extend-ignore=CCR001 src`

Код возврата **0**

    (нет вывода)

## Когнитивная сложность

`python -m flake8 --select=CCR001 --max-cognitive-complexity=7 src`

Код возврата **0**

    (нет вывода)

## Pyrefly

`python -m pyrefly check --config pyrefly.toml --min-severity=warn`

Код возврата **0**

     INFO Checking project configured at `pyrefly.toml`
     INFO 0 diagnostics

## Vulture

`python -m vulture src vulture_whitelist.py`

Код возврата **0**

    (нет вывода)

## Bandit

`python -m bandit -r src`

Код возврата **0**

    [main]	INFO	profile include tests: None
    [main]	INFO	profile exclude tests: None
    [main]	INFO	cli include tests: None
    [main]	INFO	cli exclude tests: None
    [main]	INFO	running on Python 3.13.9
    Run started:2026-12-11 19:11:32.060081+00:00

    Test results:
    	No issues identified.

    Code scanned:
    	Total lines of code: 511
    	Total lines skipped (#nosec): 0
    	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 2

    Run metrics:
    	Total issues (by severity):
    		Undefined: 0
    		Low: 0
    		Medium: 0
    		High: 0
    	Total issues (by confidence):
    		Undefined: 0
    		Low: 0
    		Medium: 0
    		High: 0
    Files skipped (0):

## Pytest

`python -m pytest -q`

Код возврата **0**

    .......................................................................  [100%]
    71 passed in 6.19s
