# Using fjell-lib-fs 0.1.0a1 with an agent

A file name is a physical representation of an address. The first writer's content and full parent path must survive both restart and retry.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `FileStore`, `save_snapshot`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Resolve a path using the store and a synthetic key, then reopen in another instance. A complete snapshot export and a conditional single-record change have different failure cases. Test both if the application uses both.

**Skip it when appropriate.** A transient computation with no reopen requirement can use the in-memory store.

**First test.** Race two creates for the same address with different amounts. Require a single winner and an unchanged winner on a subsequent duplicate.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.

---

## Working in the source repository

The following project notes apply to the source checkout. Some commands and links refer to tests or tools omitted from installed packages. Check the cited revision before comparing results.

# Fjell lib-fs for Python

Work in `src/fjell_lib_fs/__init__.py` and its tests. Keep changes within this component. Hold the lock for comparisons and publication. Always check stored identity.

Read [the playbooks](docs/playbooks.md) and the public API in [README.md](README.md).
Use Python 3.11+. Keep direct Fjell dependencies pinned to reviewed commits. Do not
introduce a dependency on the integration package or reach into a sibling working tree.
Exercise failure paths with synthetic data in a disposable environment. Keep credentials
and real customer data out of code, fixtures, logs and test output.

Add a failing regression for the smallest relevant input, implement the fix and run
the commands below. Report revisions, enabled features, backend versions, skipped
checks and residual risks. Publishing and deployments are separate tasks.

```sh
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_lib_fs --cov-branch
python -m build
```
