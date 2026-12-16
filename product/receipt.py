"""Ảnh phiếu giao → lõi: đọc mã đơn và ngày giao kèm vùng ảnh (Ngày 25)."""
from __future__ import annotations

import re
from datetime import datetime

_ID = re.compile(r"Mã đơn:\s*(DH-\d{3})\b")
_DATE = re.compile(r"Ngày giao:\s*(\S+)")


def parse(blocks: list[dict]) -> dict:
    """Trả slot theo hợp đồng anh_phieu (docs/CONTRACTS.md). """
    out = {"order_id": None, "order_bbox": None, "delivered_date": None, "date_bbox": None,
           "raw_text": [b["text"] for b in blocks], "ask_back": False}
    for b in blocks:
        m = _ID.search(b["text"])
        if m and out["order_id"] is None:
            out["order_id"], out["order_bbox"] = m.group(1), list(b["bbox"])
        d = _DATE.search(b["text"])
        if d and out["delivered_date"] is None:
            raw = d.group(1)
            value = None
            for pat, fmt in (
                (r"^\d{4}-\d{2}-\d{2}$", "%Y-%m-%d"),
                (r"^\d{2}/\d{2}/\d{4}$", "%d/%m/%Y"),
                (r"^\d{2}-\d{2}-\d{4}$", "%d-%m-%Y"),
            ):
                if re.match(pat, raw):
                    try:
                        value = datetime.strptime(raw, fmt).date().isoformat()
                        break
                    except ValueError:
                        pass
            if value is None:
                continue                         # ngày nhoè/sai định dạng: bỏ qua để ask_back
            out["delivered_date"], out["date_bbox"] = value, list(b["bbox"])
    out["ask_back"] = out["delivered_date"] is None
    return out
