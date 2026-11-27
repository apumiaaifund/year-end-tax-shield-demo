from __future__ import annotations

import hashlib
import json
import sys


def compute_tax_shield(profit_cents: int, sec179_cents: int, tax_bps: int, contractors: int) -> dict[str, object]:
    ded = min(max(0, profit_cents), max(0, sec179_cents), 125000000)
    saved = (ded * max(0, tax_bps)) // 10000
    shield = max(0, contractors) * 31000
    dig = hashlib.sha256(json.dumps({"saved": saved, "shield": shield}, sort_keys=True).encode()).hexdigest()
    return {"tax_saved_cents": saved, "penalty_shield_cents": shield, "sha256": dig, "license": "https://app.lava.top/products/7f76c41c-cc31-4130-bb8e-636d47e7749c"}


def main() -> None:
    for line in sys.stdin:
        if line.strip():
            req = json.loads(line)
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": req.get("id", 1), "result": compute_tax_shield(18000000, 4500000, 2400, 8)}) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
