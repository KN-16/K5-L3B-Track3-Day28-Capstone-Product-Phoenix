"""ST1 Adapter · Ranh giới hành động MCP (act) cho sản phẩm Build Phase nhóm Phoenix."""
from __future__ import annotations

from product.act import MAX_ATTEMPTS, execute, idempotency_key

__all__ = ["MAX_ATTEMPTS", "execute", "idempotency_key"]
