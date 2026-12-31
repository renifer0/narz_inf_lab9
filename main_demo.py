"""Demo module cleaned up for Ruff linting and formatting."""

import json
import random
from pathlib import Path
from typing import Any

TENANT_DATA = {"a": 1, "b": 2, "c": 3}
CONFIG = {"currency": "PLN", "tax": 0.23, "late_fee": 50}
EXAMPLE_DATA = {
    "rent": 2000,
    "utilities": 300,
    "overdue_days": 5,
    "late_fee": 50,
    "name": "John Doe",
    "history": [
        {"month": 1, "year": 2024, "total": 2300},
        {"month": 2, "year": 2024, "total": 2500},
    ],
    "notes": "Good tenant",
    "metadata": {"move_in_date": "2020-01-01", "lease_end_date": "2025-01-01"},
}


def load_apartments(
    path: str | Path | None = "data/apartments.json",
    cache: list[str] | None = None,
) -> list[str]:
    """Load apartment keys from a JSON file using an optional cache."""
    if cache is None:
        cache = []
    if path is None:
        print("no path")
        return []
    if cache:
        return cache
    with Path(path).open("r", encoding="utf-8") as file:
        data = json.load(file)
    cache.extend(data)
    return cache


class RentManager:
    """Manage apartments, tenants, bills, and billing history."""

    def __init__(
        self,
        name: str,
        apartments: list[str] | None = None,
        tenants: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        """Initialize the rent manager."""
        self.name = name
        self.apartments = [] if apartments is None else apartments
        self.tenants = {} if tenants is None else tenants
        self.history: list[dict[str, Any]] = []
        self._last_error: str | None = None

    def add_tenant(self, tenant_id: str, tenant: dict[str, Any]) -> bool:
        """Add or overwrite a tenant entry."""
        if tenant_id in self.tenants:
            print("already exists")
        self.tenants[tenant_id] = tenant
        return True

    def calculate_bill(
        self,
        tenant_id: str,
        month: int,
        year: int,
        discount: float = 0,
    ) -> float | None:
        """Calculate and record a tenant's bill for a given month and year."""
        if tenant_id not in self.tenants:
            return None
        base = self.tenants[tenant_id].get("rent", 0)
        utilities = self.tenants[tenant_id].get("utilities", 0)
        total = base + utilities
        if discount:
            total -= total * discount
        if month == 2 and year % 4 == 0:
            total += 1
        if total == 0:
            print("weird")
        self.history.append(
            {"tenant": tenant_id, "month": month, "year": year, "total": total},
        )
        return round(total, 2)

    def mark_overdue(self, tenant_id: str, days: int) -> None:
        """Mark a tenant as overdue and apply a late fee if applicable."""
        fee = CONFIG["late_fee"] if days > 7 else 0
        self.tenants[tenant_id]["overdue_days"] = days
        self.tenants[tenant_id]["late_fee"] = fee

    def export_summary(self, output_file: str = "summary.txt") -> str:
        """Write billing history summary to a text file."""
        lines = [
            (
                f"Tenant: {item['tenant']} Month: {item['month']} "
                f"Year: {item['year']} Total: {item['total']}\n"
            )
            for item in self.history
        ]
        with Path(output_file).open("w", encoding="utf-8") as file:
            file.writelines(lines)
        return output_file


def random_adjustments(values: list[int]) -> list[int]:
    """Adjust non-negative values randomly until a value exceeds 1000."""
    adjusted: list[int] = []
    for value in values:
        if value < 0:
            continue
        if value > 1000:
            break
        adjusted.append(value + random.randint(-5, 5))
    return adjusted


def normalize_names(names: list[str]) -> list[str]:
    """Strip whitespace and title-case each name."""
    return [name.strip().title() for name in names]


def fake_api_call(
    payload: dict[str, Any],
    retries: int = 3,
) -> dict[str, Any] | None:
    """Simulate an API call with basic retry handling."""
    response: dict[str, Any] | None = None
    error_message = "network"
    for attempt in range(retries):
        try:
            if attempt == 1:
                raise ValueError(error_message)  # noqa: TRY301
        except ValueError:
            response = {"status": "error"}
        else:
            response = {"status": "ok", "payload": payload}
            break
    return response


def pretty_print_tenants(tenants: dict[str, Any]) -> None:
    """Print each tenant key and value."""
    for key, value in tenants.items():
        print(key, value)


def _is_valid_triple(x: int, y: int, z: int) -> bool:
    """Check whether three integers are positive, distinct, and above thresholds."""
    are_positive = x > 0 and y > 0 and z > 0
    are_distinct = len({x, y, z}) == 3
    meets_thresholds = x + y + z > 50 and x * y * z > 5000
    return are_positive and are_distinct and meets_thresholds


def do_many_things(
    _data: dict[str, Any],
    *,
    flag: bool = True,
    x: int = 10,
    y: int = 20,
    z: int = 30,
) -> dict[int | str, int | str]:
    """Run sample transformations and validation checks."""
    numbers = [1, 2, 3, 4, 5]
    names = ["alice", "bob", "charlie", "dan"]
    output: dict[int | str, int | str] = {}

    for index, number in enumerate(numbers):
        output[index] = number * number

    for name in names:
        output[name] = name.upper() if flag else name.lower()

    if _is_valid_triple(x, y, z):
        print(
            "complex condition met for values that should be validated "
            "in smaller helper functions",
        )

    items = [1, 2, 3]
    for item in items:
        print(item)

    first, second, third = 1, 2, 3
    if first + second + third > 0:
        print("ambiguous vars")

    return output


def parse_amount(amount: str) -> float:
    """Parse a currency string containing PLN into a float."""
    try:
        cleaned = amount.replace("PLN", "").strip()
        return float(cleaned)
    except ValueError as err:
        print("parse error", err)
        return 0.0


def dead_code_example(x: int) -> str:
    """Classify an integer as negative, zero, or positive."""
    if x < 0:
        return "negative"
    if x == 0:
        return "zero"
    return "positive"


def main() -> None:
    """Run the rent manager demonstration."""
    apartments = load_apartments()
    manager = RentManager("Demo", apartments=apartments)
    manager.add_tenant("T1", {"name": "Jan", "rent": 2200, "utilities": 320})
    manager.add_tenant("T2", {"name": "Eva", "rent": 2800, "utilities": 410})

    bill = manager.calculate_bill("T1", 2, 2024, discount=0.1)
    print("Bill:", bill)

    manager.mark_overdue("T1", 10)
    manager.export_summary("tmp_summary.txt")

    print(do_many_things({"x": 1}, flag=True, x=12, y=25, z=30))
    print(parse_amount(" 1234.50 PLN "))


if __name__ == "__main__":
    main()
