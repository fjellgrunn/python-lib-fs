from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from fjell_core import Conflict, Duplicate
from fjell_types import Invalid, Key, loads

from fjell_lib_fs import FileStore, save_snapshot

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]


def test_reopen_retry_and_stale_writes(tmp_path):
    db = FileStore(tmp_path)
    key = ENTRY.key
    assert db.get(key) is None
    db.create(ENTRY)
    db = FileStore(tmp_path)
    edit = ENTRY.with_fields(revision=1)
    with pytest.raises(Duplicate):
        db.create(edit)
    assert db.get(key) == ENTRY
    db.replace(ENTRY, edit)
    with pytest.raises(Conflict):
        db.replace(ENTRY, ENTRY)
    with pytest.raises(Conflict):
        db.remove(ENTRY)
    with pytest.raises(Invalid):
        db.replace(edit, ITEMS[0])
    assert db.get(key) == edit
    db.remove(edit)
    assert db.get(key) is None
    assert (
        db.path(key).relative_to(tmp_path).as_posix()
        == "26/269f0d343145b82c8a06926cc5d54c6db7cbce8a5be7b2846a57b83cb2ca7e06.json"
    )


def test_stale_file_and_readback(tmp_path):
    store = FileStore(tmp_path)
    store.create(ENTRY)
    store.path(ENTRY.key).write_text(ITEMS[-1].to_json())
    with pytest.raises(Invalid):
        store.get(ENTRY.key)
    assert store.path(Key("name", "../../bad")).is_relative_to(tmp_path)
    save_snapshot(tmp_path / "items.json", ITEMS)
    with pytest.raises(Duplicate):
        save_snapshot(tmp_path / "items.json", [])
    assert loads((tmp_path / "items.json").read_text()) == ITEMS


def test_only_one_concurrent_file_writer(tmp_path):
    def attempt(i):
        store = FileStore(tmp_path)
        item = ENTRY.with_fields(amountMinor=i)
        try:
            store.create(item)
        except Duplicate:
            return None
        return item

    with ThreadPoolExecutor(6) as pool:
        winners = [r for r in pool.map(attempt, range(12)) if r]
    assert winners == [FileStore(tmp_path).get(ENTRY.key)]
    assert len(winners) == 1
