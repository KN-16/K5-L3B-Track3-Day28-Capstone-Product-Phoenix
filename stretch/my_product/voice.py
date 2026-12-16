"""ST1 Adapter · Ranh giới giọng nói (giong_noi) cho sản phẩm Build Phase nhóm Phoenix."""
from __future__ import annotations

import re

WORD2DIGIT = {
    "không": "0", "linh": "0", "lẻ": "0",
    "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
    "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7",
    "tám": "8", "chín": "9",
}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số", "mã"}
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN_PREFIX = re.compile(r"đê\s+hát", re.I)
_TOKEN = re.compile(r"[^\s,.!?]+")


def parse(transcript: str, *, support_le_zero: bool = True) -> dict:
    """Chuẩn hoá mã đơn từ transcript hội thoại Build Phase theo hợp đồng giong_noi."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    digit_map = WORD2DIGIT if support_le_zero else {k: v for k, v in WORD2DIGIT.items() if k != "lẻ"}
    candidates: list[tuple[int, str, float, str]] = []
    for m in _WRITTEN.finditer(transcript):
        candidates.append((m.end(), f"DH-{m.group(2)}", 0.95, m.group(0)))
    for pm in _SPOKEN_PREFIX.finditer(transcript):
        digits: list[str] = []
        last_end = pm.end()
        for tm in _TOKEN.finditer(transcript, pm.end()):
            tok = tm.group(0).lower()
            if tok in digit_map:
                digits.append(digit_map[tok])
                last_end = tm.end()
            elif tok in FILLERS:
                continue
            else:
                break
            if len(digits) == 3:
                candidates.append((last_end, "DH-" + "".join(digits), 0.85, transcript[pm.start():last_end]))
                break
    if candidates:
        _, oid, conf, ev = max(candidates, key=lambda c: c[0])
        out.update(order_id=oid, confidence=conf, evidence=ev, ask_back=False)
    return out
