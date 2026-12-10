"""
Declared AI use: drafted with help from an AI assistant (Claude). Reviewed by Wayne Tong
"""

import json
import os
import tempfile

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mock_data")


def _path(name: str) -> str:
    return os.path.join(DATA_DIR, f"{name}.json")


def load(name: str, default):
    """Read one "table". Gives back `default` if the file doesn't exist yet."""
    try:
        with open(_path(name), encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save(name: str, data) -> None:
    """Write one "table" safely (write a temp file, then swap it in)."""
    os.makedirs(DATA_DIR, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=DATA_DIR, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp, _path(name))


def add_to_ledger(entry: dict) -> None:
    """Add one fulfilled vendor order to the settlement ledger (no duplicates)."""
    ledger = load("ledger", [])
    if not any(e.get("ledgerEntryId") == entry.get("ledgerEntryId") for e in ledger):
        ledger.append(dict(entry, settled=False))
        save("ledger", ledger)


def unsettled_ledger() -> list:
    """Ledger entries not yet paid out or refunded."""
    return [e for e in load("ledger", []) if not e.get("settled")]


def mark_settled(vendor_order_ids, how: str, reference: str, when: str) -> None:
    """Mark ledger entries as paid out (or refunded) so the next run skips them."""
    ids = set(vendor_order_ids)
    if not ids:
        return
    ledger = load("ledger", [])
    changed = False
    for e in ledger:
        if e.get("vendorOrderId") in ids and not e.get("settled"):
            e.update(settled=True, settledHow=how, settledRef=reference, settledAt=when)
            changed = True
    if changed:
        save("ledger", ledger)
