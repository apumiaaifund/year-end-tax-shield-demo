from __future__ import annotations

from src.mcp_server import compute_tax_shield


def test_mcp() -> None:
    r = compute_tax_shield(18000000, 4500000, 2400, 8)
    assert r["tax_saved_cents"] == 1080000
