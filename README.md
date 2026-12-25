[![Fjell File System · Python. Store Items in files.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/python-lib-fs.jpg)](https://getfjell.com/lib-fs.html?language=python)

[Field guide](https://getfjell.com/lib-fs.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-lib-fs) · [Connections](https://getfjell.com/architecture.html?language=python#part-lib-fs) · [Playbook](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/docs/playbooks.md) · [For agents](https://getfjell.com/agents.html)

# Fjell lib-fs for Python

> Persist Items as files. Create entry `0` twice under one parent, then under another. Only the second write under the first parent should fail.

**Source preview · Python 3.11+ · Apache-2.0**

Local JSON files with typed sharding, exclusive creates and cooperative writer locks.

Hash the UTF-8 key token with SHA-256. The first two hex digits select a shard
and the full digest names a JSON file. Reads verify the key inside the file.
All writers must share the directory lock. Use a trusted private POSIX directory
supporting advisory locks, atomic replacement and hard links. This layout is shared
between the Python and Rust previews. Existing TypeScript file trees require explicit import.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

Open `FileStore(pathlib.Path(folder))`. Use `save_snapshot(path, items)` to create
one complete export without overwriting an earlier file.

## Component boundary

- Python distribution `fjell-lib-fs` exposes `fjell_lib_fs`. See the [implementation](src/fjell_lib_fs/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core) · [validation](https://github.com/fjellgrunn/python-validation)
- The [component guide](https://getfjell.com/lib-fs.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-lib-fs)
