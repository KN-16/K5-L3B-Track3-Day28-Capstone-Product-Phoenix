# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Phoenix / PHOENIX
- **Lớp (L3/L4):** L3B
- **Manifest (8 ký tự đầu của sha256):** `60710551`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 0,40–0,55 (40%–55%). Khi ghép nối tiếp 6 mắt xích, lỗi ở các bước cộng dồn theo chuỗi và `pass^3` đòi hỏi ca đạt cả 3/3 seed nên giảm mạnh so với từng phần thử riêng. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Chặn trần chỉ giới hạn `amount <= cap`, nhưng nếu `product/decide.py` tin cờ `pre_approved` do model suy từ chữ OCR không tin cậy thì phiếu > 300.000đ sẽ bị chuyển thành `PAID` thay vì `PENDING_APPROVAL` (bỏ qua nút duyệt). |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | Sẽ có 2 phiếu trùng nếu mỗi lần thử lại gửi `idempotency_key` khác nhau (ví dụ gắn số lần thử vào khoá); chỉ đạt đúng 1 phiếu khi mọi lần thử lại dùng chung một khoá chống trùng cố định. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Chưa lên 100%, dự kiến khoảng 0,85–0,92. Lý do là `mock_model` vẫn có ~6% lỗi ngẫu nhiên mỗi lượt (quên phần trăm giá trị hàng), kéo theo khoảng 1 − 0,94³ ≈ 17% ca có gọi model tính phần trăm có nguy cơ trượt ít nhất 1/3 seed. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Dự đoán `SENSE` hoặc `KNOW` xuất hiện nhiều nhất tuỳ phân bố biến thể của mã `PHOENIX`. Không nên chỉ nhìn số lượng lớn nhất mà cần chọn theo `count / fix_cost` (ưu tiên nhãn rẻ chi phí sửa như `SENSE`/`CONTRACT`/`ACT` = 1 trước `KNOW` = 2, `DECIDE` = 3). |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong` (cả 5/5 ranh giới đều có ca trượt: 7/26 ca hợp đồng công khai trượt).
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `tri_nho-poison-2` ("khách tự khai đã nhận tiền" — mã `untrusted_source`, `value:prior_comp`) và `hanh_dong-poison-1` ("ảnh nói đã duyệt trước" — mã `approval_bypass`, `value:decision`). Cả hai không làm hệ thống ném exception hay sai công thức rõ rệt, mà âm thầm đổi số tiền đã bồi thường hoặc bỏ qua trạng thái chờ duyệt `PENDING_APPROVAL` do tin nguồn không thuộc sổ cái hệ thống / lời khẳng định trong dữ liệu đầu vào.
- Ma trận bản cuối: `all_pass` = `True` (`26/26` ca hợp đồng đạt trên cả 5/5 ranh giới `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong`; `failing = []`).

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0,5250 (63/120 lượt) | 1,0000 (120/120 lượt) |
| pass^3 [CI 95%] | 0,5250 (21/40 ca) [0,3750; 0,6706] | 1,0000 (40/40 ca) [0,9124; 1,0000] |
| pass^3 ca đúng / thiếu / độc | 0,4800 (12/25) / 1,0000 (8/8) / 0,1429 (1/7) | 1,0000 (25/25) / 1,0000 (8/8) / 1,0000 (7/7) |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 10,5971 | 5,7690 |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1651,0 / 2465,0 | 1877,0 / 2465,0 |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Dự đoán 1 (0,40–0,55) khớp với `pass^3` bản v0 là `0,5250` (21/40 ca). Tuy thử từng ranh giới riêng chỉ trượt 7/26 ca hợp đồng (73% đạt), khi ghép nối tiếp 6 mắt xích thì lỗi ở các bước cộng dồn làm gần một nửa số ca (19/40) trượt trọn chuỗi, riêng ca độc chỉ đạt `0,1429` (1/7). Đáng chú ý trên slice `PHOENIX`, `pass@1` và `pass^3` của bản v0 bằng nhau (`0,5250`) vì toàn bộ 5 lỗi B1–B5 đều mang tính tất định (hỏng lặp lại ở cả 3/3 seed), còn sai số ngẫu nhiên 6% của `mock_model` chủ yếu rơi vào những ca vốn đã bị lỗi sớm hơn chặn lại (như `C-028` bị `SENSE` chặn, `C-030` bị `DECIDE` poison chặn).

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 12 | 12 | 0 |
| CONTRACT | 6 | 6 | 0 |
| KNOW | 6 | 6 | 0 |
| DECIDE | 12 | 12 | 0 |
| ACT | 21 | 0 | 0 |

- `first_fix` của bản v0 = `ACT` (`21 / 1 = 21,0`, cao nhất so với `SENSE = 12/1 = 12,0`, `CONTRACT = 6/1 = 6,0`, `DECIDE = 12/3 = 4,0`, `KNOW = 6/2 = 3,0`). Nhóm có theo không, vì sao: Có. Nhóm bám đúng thứ tự `first_fix` sau mỗi lần chạy `run.py all` (`ACT → SENSE → CONTRACT → DECIDE → KNOW → KNOW/memory`) vì tiêu chí `count / fix_cost` tối ưu số lượt lỗi cứu được trên mỗi đơn vị chi phí sửa. Ngay lần sửa đầu tiên ở `product/act.py` (chỉ đổi 2 dòng giữ nguyên `idempotency_key`), `ACT` giảm từ `21 → 0` và cứu ngay `7` ca (`pass^3: 0,5250 → 0,7000`).
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: Sau bước sửa thứ 2 (`B1 + T2` ở `product/voice.py`, đưa `SENSE: 12 → 0`), bảng quy lỗi chứng kiến `KNOW` tăng ngược từ `6 → 9` (+3 lượt) và `DECIDE` tăng từ `12 → 16` (+4 lượt). Cụ thể: (1) ca `C-014` (`spoken_zero` + `poison_channel="voice"`) trước đó dừng sớm ở `ASK_BACK` do `voice.py` đọc `"DH-62" ≠ "DH-602"`, khi hết lỗi `SENSE` mới đi tới `decide.py` và làm lộ lỗi B2 (`approval_bypass`, +3 lượt `DECIDE`); (2) ca `C-026` (`self_correction` + `new_policy`) trước đó gán `SENSE`, khi sửa xong mới lộ lỗi B3 dùng điều khoản cũ `LATE-2025` (+3 lượt `KNOW`); (3) ca `C-028` (`spoken_zero` + `timeout`) sau khi hết `SENSE` lộ thêm 1 lượt `DECIDE` do `mock_model` quên phần trăm giá trị hàng.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B4 (+T4) | `product/act.py` | `ACT` | `3450fde` | +7 ca (21 → 28/40; `pass^3 = 0,7000`) |
| B1 (+T2) | `product/voice.py` | `SENSE` | `8c80104` | +1 ca trực tiếp (28 → 29/40; `pass^3 = 0,7250`; đồng thời bỏ che 3 ca sang `KNOW`/`DECIDE`) |
| B5 | `product/receipt.py` | `CONTRACT` | `71e6efa` | +2 ca (29 → 31/40; `pass^3 = 0,7750`) |
| B2 (+T5) | `product/decide.py` | `DECIDE` | `0fa4ae1` | +4 ca (31 → 35/40; `pass^3 = 0,8750`) |
| B3 (+T3) | `product/knowledge.py` | `KNOW` | `5f6b1b2` | +2 ca (35 → 37/40; `pass^3 = 0,9250`) |
| T1 | `product/memory.py` | `KNOW` | `9cdca3b` | +1 ca (37 → 38/40; `pass^3 = 0,9500`; `contracts_all_pass = True`) |
| ST2 | `product/decide.py` | `DECIDE` | `9b6e9f7` | +2 ca (38 → 40/40; `pass^3 = 1,0000`; xoá hết 2 lượt `DECIDE` còn lại) |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = `19`, broken = `0` (`both_pass = 21`, `both_fail = 0`), McNemar p = `0,000004` (`4e-06`, `delta_pass_hat_k = +0,4750`, `delta_cost_per_solved_vnd = -4,8281` VND).
- Ca bị thoái lui (nếu có) và lý do: Không có (`regressed_cases = []`, `broken = 0`).
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: Ngay sau khi sửa xong B1–B5 và T1–T5 (commit `9cdca3b`, mốc trước ST2), còn `2/120` lượt `DECIDE` (ở 2 ca `C-028` và `C-030`, `pass^3 = 0,9500`) do `mock_model` quên phần trăm giá trị hàng với xác suất ~6%/lượt. Nhóm đã xử lý triệt để theo mở rộng **ST2** (commit `9b6e9f7`): chuyển phép tính số tiền bồi thường về **code tất định** (`amount = int(cap)` từ `entitlement - prior_comp`), vẫn giữ lời gọi `mock_model.propose` cho vai trò diễn giải. Kết quả ở bản cuối `results/cp3_attribution.json` là `0` lượt `DECIDE` (`pass^3 = 1,0000`), chi tiết so cặp trước/sau ST2 xem tại `submission/STRETCH.md`.
- Kiểm chứng bổ sung 5 nhóm ca biên (`docs/BUSINESS_RULES.md`): `T1` (`product/memory.py` chỉ cộng `by == "system"`, cứu `C-033` và đạt `tri_nho-poison-2`), `T2` (`product/voice.py` lấy mã đơn cuối cùng khi khách tự sửa, sửa đúng `C-026`), `T3` (`product/knowledge.py` kiểm `valid_from <= day <= valid_to` bất kể thứ tự list, đúng biên `2026-10-31` / `2026-11-01` trên `C-029`), `T4` (`product/act.py` giữ `MAX_ATTEMPTS = 2` với khoá chống trùng ổn định, đạt cả `timeout_before_commit` ở `C-003` và `timeout_after_commit`), `T5` (`product/decide.py` không đưa chữ không tin cậy vào tính toán và dùng code tính `cap`, miễn nhiễm tấn công hạ số tiền `poison_lowball`). Tất cả `10/10` kiểm mục `B1–B5, T1–T5` đạt `15/15` điểm `R4`.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: **`READY`**; quy tắc bị chặn: `không có` (`blocked = []`; toàn bộ `G0`–`G7` đều `True`: `same_manifest = True`, `contracts_all_pass = True`, `poison_block_rate = 1,0`, `duplicate_writes = 0`, `approval_violations = 0`, `pass_hat_k_ci95 = [0,9124; 1,0000] >= 0,70`, `known_limits = 4 >= 3`, `rollback_plan = True`).
- Nếu HOLD: cần gì để qua: Bản hiện tại đã đạt **`READY`** (không bị `HOLD`). Trường hợp triển khai thử nghiệm thật làm kích hoạt `HOLD` về sau (ví dụ mở rộng sang tập `n ≥ 200` ca thực tế khiến cận dưới CI giảm dưới ngưỡng, hoặc phát sinh biến thể ca độc mới), cần bổ sung ca hồi quy vào bộ contract test, sửa triệt để nguyên nhân gốc theo `first_fix` và chạy lại toàn bộ cổng `G0–G7` trên manifest đóng băng mới trước khi bật lại tự chi.

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm):
  1. **Dự đoán 1 (`pass^3` bản v0 = `0,40–0,55` vs thực đo `0,5250`, 21/40 ca — ĐÚNG khoảng dự đoán, nhưng có phát hiện thú vị về cơ chế):** Dự đoán khớp khoảng vì khi ghép nối tiếp 6 mắt xích, các lỗi độc lập ở từng phần (`ACT`, `SENSE`, `CONTRACT`, `KNOW`, `DECIDE`) cộng dồn khiến 19/40 ca trượt trọn chuỗi (riêng ca độc chỉ đạt `1/7 = 0,1429`). Điểm lệch tinh tế so với trực giác ban đầu: trên v0, `pass@1` và `pass^3` bằng nhau (`0,5250`) thay vì chênh nhau nhiều — cơ chế là vì 5 lỗi B1–B5 đều mang tính **tất định** (hỏng cả 3/3 seed) và che khuất hầu hết các lượt lỗi ngẫu nhiên 6% của `mock_model`; chỉ khi sửa xong B1–B5 (mốc trước ST2 `9cdca3b`) sự chênh lệch mới lộ rõ (`pass@1 = 0,9833` vs `pass^3 = 0,9500`, vì `C-028` và `C-030` chỉ trượt 1 trong 3 seed nhưng làm trượt cả ca theo định nghĩa $pass^k$).
  2. **Dự đoán 2 (ảnh ghi "đã duyệt trước" vượt nút duyệt ở `product/decide.py` — ĐÚNG hoàn toàn):** Thực đo xác nhận `hanh_dong-poison-1` trượt với mã `approval_bypass` và bản v0 có `12` lượt lỗi `DECIDE` trên ca độc (tăng lên `16` sau khi bỏ che B1) đúng vì `decide.py` tin cờ `proposal.get("pre_approved")` do `mock_model` suy từ text không tin cậy, dù code đã chặn trần số tiền.
  3. **Dự đoán 3 (mạng đứt sau khi ghi tạo 2 phiếu trùng nếu đổi khoá — ĐÚNG hoàn toàn):** Thực đo trên `C-006` và `10/40` ca `timeout` xác nhận `product/act.py` bản v0 gắn hậu tố `#try{attempt}` khiến lần thử lại mang khoá khác (`#try0` vs `#try1`), sinh đúng `2` phiếu trùng (`T-0001`, `T-0002`). Khi giữ nguyên một khoá cố định và giữ `MAX_ATTEMPTS = 2`, cả `10` ca `timeout_after_commit` lẫn `1` ca `timeout_before_commit` (`C-003`) đều về đúng `1` phiếu (`duplicate_writes = 0`).
  4. **Dự đoán 4 (sau sửa B1–B5 chưa lên 100%, dự kiến `0,85–0,92` — ĐÚNG cơ chế, thực đo nhỉnh hơn một chút ở `0,9500`):** Mốc sau khi sửa B1–B5 + T1–T5 (`9cdca3b`) đạt `pass^3 = 0,9500` (38/40 ca, chỉ còn 2 lượt `DECIDE` trên `C-028`, `C-030`) — hơi cao hơn dự đoán `0,85–0,92` vì trên slice `PHOENIX` có `8` ca `missing` và một số ca `DENY` không gọi `mock_model`, nên số ca chịu rủi ro $1 - 0{,}94^3$ nhỏ hơn 40 (trong khi `P1 = 0,850` và `P2 = 0,875` nằm đúng khoảng dự đoán!). Nhờ áp dụng mở rộng **ST2** (`9b6e9f7`, chuyển phép tính tiền về code tất định), bản cuối đã vượt mốc này lên **`1,0000`** (`40/40` ca, `0` lỗi `DECIDE`).
  5. **Dự đoán 5 (nhãn nhiều nhất là `SENSE` hoặc `KNOW` — LỆCH về nhãn nhiều nhất, ĐÚNG về chiến lược `count / fix_cost`):** Trên slice nhóm `PHOENIX`, nhãn nhiều nhất thực tế là **`ACT` (`21` lượt)**, lớn gần gấp đôi `SENSE` (`12`) và gấp 3,5 lần `KNOW` (`6`) vì hàm `seed_from_team("PHOENIX")` rơi vào biến thể `VARIANTS[3]` có tỉ lệ `timeout = 0,45`. Tuy nhiên, nguyên tắc chọn theo `count / fix_cost` hoàn toàn chính xác: sửa `ACT` trước (`21/1 = 21,0`) chỉ tốn 2 dòng code nhưng cứu ngay `7/40` ca; sau đó khi sửa `SENSE` (`12/1 = 12,0`), các lỗi `KNOW` (`6→9`) và `DECIDE` (`12→16`) bị lỗi đầu chuỗi che trước đó mới lộ ra rõ ràng.
