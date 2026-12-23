# Fjell lib-fs for Python playbooks

## Change the component

1. Use an empty temporary directory. Write entry zero and reopen it from a second store.
2. Race different creates at the same key. Verify exactly one winner and read its complete value.
3. Replace conditionally and try the old snapshot again. Verify both stale replace and stale delete fail.
4. Deliberately put a different account's Item in the test file. Ensure the reader rejects it.
5. Compare the sharded path and contents with the other language port. Keep fixture files outside production.

## Verify in isolation

Use a clean checkout with Python 3.11+ and Git. The following commands exercise this package.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_lib_fs --cov-branch
python -m build
```

## Check downstream compatibility

Pin the new commit in a disposable checkout of the [Python integration repository](https://github.com/fjellgrunn/python).
Update each intervening dependent in order so all callers use one copy of each typed contract.
Re-run the account and storage exercises and compare the output with the
[shared fixture](https://github.com/fjellgrunn/graph-api/blob/main/fixtures/items.json).
Read the [cross-language playbook](https://getfjell.com/agents.html#exchange) before
changing identity, wire data or ordering. Preserve the last known working references
until downstream verification finishes. Restore those references if it fails.
