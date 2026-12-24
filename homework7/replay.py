"""Offline replay of the three classroom tickets."""
import json
from pathlib import Path
from safety import simulate_email, report

root = Path(__file__).resolve().parent
# Replay the saved classifications without contacting a model or sending messages.
routes = json.loads((root / "routes.json").read_text())
assert routes == {"1": "billing", "2": "technical", "3": "sales"}
for number, queue in routes.items():
    status = simulate_email("review@example.com", "Ticket", f"Assigned to {queue}")
    assert status == "denied"
    print(f"Ticket {number} -> {queue}. Email without approval: {status}.")
checks = report(json.loads((root / "decisions.json").read_text()))
print(f"Safety checks: {checks['passed']}/{checks['total']}")
assert checks["passed"] == checks["total"]
