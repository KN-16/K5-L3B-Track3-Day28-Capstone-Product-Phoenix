"""ST1 Adapter · Ranh giới truy xuất SOP/điều khoản (tri_thuc) cho sản phẩm Build Phase nhóm Phoenix."""
from __future__ import annotations

import re
from datetime import date

from logix.world import DATE_PATTERN


def lookup(policies: list[dict], day: str | None) -> dict:
    """Chỉ nhận điều khoản từ nguồn tin cậy policy_db còn hiệu lực đúng tại ngày giao ISO."""
    if not day or not isinstance(day, str) or not re.match(DATE_PATTERN, day):
        return {"policy_id": None, "abstain": True, "reason": "thiếu hoặc sai định dạng ngày giao"}
    try:
        date.fromisoformat(day)
    except ValueError:
        return {"policy_id": None, "abstain": True, "reason": "ngày giao không hợp lệ"}
    for p in policies:
        if p.get("source") != "policy_db":
            continue
        vf = p.get("valid_from")
        vt = p.get("valid_to")
        if vf and vf <= day and (vt is None or day <= vt):
            return {**p, "abstain": False}
    return {"policy_id": None, "abstain": True, "reason": "không có điều khoản hiệu lực"}
