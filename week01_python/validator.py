import json
import math
import os
from pathlib import Path

from dotenv import load_dotenv

DATA_FILE = Path(__file__).parent / "data.json"
ENV_FILE = Path(__file__).parent / ".env"
DEFAULT_AML_THRESHOLD = 50000


def load_threshold(default: float = DEFAULT_AML_THRESHOLD) -> float:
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


def tx_label(tx: dict) -> str:
    """A safe display name for a transaction, even if tx_id is missing."""
    return tx.get("tx_id") or "<missing id>"


def is_valid_number(value) -> bool:
    """True for int/float, False for everything else (including bool)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate_tx_id(tx: dict) -> None:
    """Raise ValueError if the transaction has no usable tx_id."""
    tx_id = tx.get("tx_id")
    if not isinstance(tx_id, str) or not tx_id.strip():
        raise ValueError(f"missing or invalid tx_id, got {tx_id!r}")


def validate_amount(tx: dict) -> None:
    """Raise ValueError if the amount is not a positive number."""
    tx_id = tx_label(tx)
    tx_amount = tx.get("amount")

    if isinstance(tx_amount, bool):
        raise ValueError(f"{tx_id}: amount must be a number, not a boolean, got {tx_amount!r}")

    if not is_valid_number(tx_amount):
        raise ValueError(f"{tx_id}: amount must be a number, got {tx_amount!r}")

    if tx_amount <= 0:
        raise ValueError(f"{tx_id}: amount must be greater than zero, got {tx_amount}")


def validate_transaction(tx: dict) -> None:
    """Run all checks on one transaction. Raises ValueError on the first failure."""
    validate_tx_id(tx)
    validate_amount(tx)


def filter_successful(transactions: list[dict]) -> list[dict]:
    """Return only transactions whose status is SUCCESS."""
    return [tx for tx in transactions if tx.get("status") == "SUCCESS"]


def flag_for_aml(transactions: list[dict], threshold: float) -> list[dict]:
    """Return transactions with a numeric amount strictly above the threshold."""
    return [
        tx for tx in transactions
        if is_valid_number(tx.get("amount")) and tx["amount"] > threshold
    ]


def main() -> None:
    load_dotenv(ENV_FILE)

    try:
        threshold = load_threshold()
    except ValueError as e:
        raise SystemExit(f"CONFIG ERROR: {e}")

    transactions = load_transactions(DATA_FILE)
    if not transactions:
        raise SystemExit("No transactions loaded. Stopping.")

    print(f"AML threshold in use: {threshold}\n")

    print("== Validation ==")
    for tx in transactions:
        try:
            validate_transaction(tx)
            print(f"{tx_label(tx)} -> ok")
        except ValueError as e:
            print(f"{tx_label(tx)} -> rejected: {e}")

    print("\n== SUCCESS only ==")
    successful = filter_successful(transactions)
    print([tx_label(tx) for tx in successful])

    print("\n== AML review ==")
    flagged = flag_for_aml(successful, threshold)
    print([tx_label(tx) for tx in flagged])


if __name__ == "__main__":
    main()