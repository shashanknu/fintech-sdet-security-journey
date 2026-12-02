import json
import math
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

DATA_FILE = Path(__file__).parent / "data.json"


def load_threshold(default: float = 50000) -> float:
    """Read AML_THRESHOLD from the environment. Raises ValueError if it's invalid."""
    raw = os.getenv("AML_THRESHOLD")
    if raw is None:
        return default
    try:
        value = float(raw)
    except ValueError:
        raise ValueError(f"AML_THRESHOLD must be a number, got {raw!r}")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"AML_THRESHOLD must be a positive number, got {raw!r}")
    return value


try:
    AML_THRESHOLD = load_threshold()
except ValueError as e:
    raise SystemExit(f"CONFIG ERROR: {e}")


def load_transactions(path: Path) -> list[dict]:
    """Load transactions from a JSON file. Returns [] if the file can't be read."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"ERROR: data file not found: {path}")
        return []
    except json.JSONDecodeError as e:
        print(f"ERROR: {path.name} is not valid JSON: {e}")
        return []


def is_valid_number(value) -> bool:
    """True for int/float, False for everything else (including bool)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate_amount(tx: dict) -> None:
    """Raise ValueError if the amount is not a positive number."""
    tx_id = tx.get("tx_id")
    tx_amount = tx.get("amount")

    if isinstance(tx_amount, bool):
        raise ValueError(f"{tx_id}: amount must be a number, not a boolean, got {tx_amount!r}")

    if not is_valid_number(tx_amount):
        raise ValueError(f"{tx_id}: amount must be a number, got {tx_amount!r}")

    if tx_amount <= 0:
        raise ValueError(f"{tx_id}: amount must be greater than zero, got {tx_amount}")


def filter_successful(transactions: list[dict]) -> list[dict]:
    """Return only transactions whose status is SUCCESS."""
    return [tx for tx in transactions if tx.get("status") == "SUCCESS"]


def flag_for_aml(transactions: list[dict]) -> list[dict]:
    """Return transactions with a numeric amount above the AML threshold."""
    return [
        tx for tx in transactions
        if is_valid_number(tx.get("amount")) and tx["amount"] > AML_THRESHOLD
    ]


# --- Run section: functions above judge, this part prints ---

transactions = load_transactions(DATA_FILE)
if not transactions:
    raise SystemExit("No transactions loaded. Stopping.")

print(f"AML threshold in use: {AML_THRESHOLD}\n")

print("== Validation ==")
for tx in transactions:
    try:
        validate_amount(tx)
        print(f"{tx['tx_id']} -> ok")
    except ValueError as e:
        print(f"{tx.get('tx_id')} -> rejected: {e}")

print("\n== SUCCESS only ==")
successful = filter_successful(transactions)
print([tx["tx_id"] for tx in successful])

print("\n== AML review ==")
flagged = flag_for_aml(successful)
print([tx["tx_id"] for tx in flagged])