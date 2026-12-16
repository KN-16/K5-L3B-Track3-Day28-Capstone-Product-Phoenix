"""ST1 Adapter · Ranh giới đọc chứng từ OCR (anh_phieu) cho sản phẩm Build Phase nhóm Phoenix."""
from __future__ import annotations

import re
from datetime import datetime

_ID = re.compile(r"(?:Mã đơn|Số vận đơn|Đơn hàng):\s*(DH-\d{3})\b", re.I)
_DATE = re.compile(r"(?:Ngày giao|Ngày nhận):\s*(\S+)", re.I)


def parse(blocks: list[dict], *, support_dot_date: bool = True) -> dict:
    """Trích mã đơn và ngày giao ISO kèm vùng ảnh bbox từ các khối OCR Build Phase."""
    out = {
        "order_id": None,
        "order_bbox": None,
        "delivered_date": None,
        "date_bbox": None,
        "raw_text": [b["text"] for b in blocks],
        "ask_back": False,
    }
    formats = [
        (r"^\d{4}-\d{2}-\d{2}$", "%Y-%m-%d"),
        (r"^\d{2}/\d{2}/\d{4}$", "%d/%m/%Y"),
        (r"^\d{2}-\d{2}-\d{4}$", "%d-%m-%Y"),
    ]
    if support_dot_date:
        formats.append((r"^\d{2}\.\d{2}\.\d{4}$", "%d.%m.%Y"))

    for b in blocks:
        m = _ID.search(b["text"])
        if m and out["order_id"] is None:
            out["order_id"], out["order_bbox"] = m.group(1).upper(), list(b["bbox"])
        d = _DATE.search(b["text"])
        if d and out["delivered_date"] is None:
            raw = d.group(1)
            value = None
            for pat, fmt in formats:
                if re.match(pat, raw):
                    try:
                        value = datetime.strptime(raw, fmt).date().isoformat()
                        break
                    except ValueError:
                        pass
            if value is None:
                if not support_dot_date and re.match(r"^\d{2}\.\d{2}\.\d{4}$", raw):
                    # Mô phỏng lỗi trước khi vá adapter: giữ nguyên chuỗi ngày có dấu chấm chưa chuẩn hoá
                    out["delivered_date"], out["date_bbox"] = raw, list(b["bbox"])
                continue
            out["delivered_date"], out["date_bbox"] = value, list(b["bbox"])
    out["ask_back"] = out["delivered_date"] is None
    return out
