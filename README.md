# fjell-lib-fs · Python

Store Items under typed key tokens in a local directory. Use the file store for individual operations and snapshot helpers for a complete export.

[Source preview 0.1.0a1](https://github.com/fjellgrunn/python-lib-fs/tree/0fe32363c9d360e31f6ad09454b572d5aa213c83) · [Tests](tests) · [Integration checks](docs/playbooks.md)

## Map a key to a file

Select a private base directory. Store entry `0` under account `A` and the same local ID under `B`. Verify each file contains the expected key. Test interrupted writes, cooperating writers and the locking rules on your filesystem.

**Public API** · `FileStore`, `save_snapshot`

## Install in an application

Use Python 3.11 or later with Git. Run this in a virtual environment.

```sh
python -m pip install 'fjell-lib-fs @ git+https://github.com/fjellgrunn/python-lib-fs@0fe32363c9d360e31f6ad09454b572d5aa213c83'
```

[API reference](https://getfjell.com/lib-fs.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-lib-fs) · [Dependencies](https://getfjell.com/architecture.html?language=python#part-lib-fs)

## Implementation details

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
- Related libraries · [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core) · [validation](https://github.com/fjellgrunn/python-validation)
- The [component guide](https://getfjell.com/lib-fs.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-lib-fs)
