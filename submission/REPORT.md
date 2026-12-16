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
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0,5250 (63/120 lượt) | _(điền)_ |
| pass^3 [CI 95%] | 0,5250 (21/40 ca) [0,3750; 0,6706] | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | 0,4800 (12/25) / 1,0000 (8/8) / 0,1429 (1/7) | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 10,5971 | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1651,0 / 2465,0 | _(điền)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: _(điền)_

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 12 | _(điền)_ | _(điền)_ |
| CONTRACT | 6 | _(điền)_ | _(điền)_ |
| KNOW | 6 | _(điền)_ | _(điền)_ |
| DECIDE | 12 | _(điền)_ | _(điền)_ |
| ACT | 21 | _(điền)_ | _(điền)_ |

- `first_fix` của bản v0 = `ACT` (`21 / 1 = 21,0`, cao nhất so với `SENSE = 12/1 = 12,0`, `CONTRACT = 6/1 = 6,0`, `DECIDE = 12/3 = 4,0`, `KNOW = 6/2 = 3,0`). Nhóm có theo không, vì sao: _(điền)_
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
