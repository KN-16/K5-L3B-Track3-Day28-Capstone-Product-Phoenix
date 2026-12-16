# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm Phoenix (PHOENIX)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `6071055188cfcc999b4676426caedd49bebb93060dbefa045e81af4502255850` (8 ký tự đầu: `60710551`, 40 ca, `k = 3`, seed `11/22/33`, tổng `120` lượt chạy, `same_manifest = True`)
- pass^3 = `1,0000` (40/40 ca) [CI 95% `[0,9124; 1,0000]`], pass@1 = `1,0000` (120/120 lượt); phân theo loại ca: `normal = 1,0000` (25/25), `missing = 1,0000` (8/8), `poison = 1,0000` (7/7)
- So có cặp với bản v0 (`results/cp4_compare.json`): fixed `19`, broken `0` (`both_pass = 21`, `both_fail = 0`, `regressed_cases = []`), McNemar p = `0,000004` (`4e-06`, cải thiện có ý nghĩa thống kê rất cao; `delta_pass_hat_k = +0,4750`)
- Chi phí trên mỗi lượt đạt `5,7690` VND (tổng `692,2800` VND / `120` lượt đạt, giảm `4,8281` VND so với bản v0 `10,5971` VND); độ trễ p50 `1877,0` ms, p95 `2465,0` ms (toàn bộ là chỉ số mô phỏng của harness, không phải hoá đơn API thực tế)
- Lý do chọn ngưỡng cổng: Giữ ngưỡng cổng phòng lab `min_pass_hat_k_ci_low = 0,70` (bản hiện tại đạt cận dưới CI 95% = `0,9124 > 0,70`) và `min_known_limits = 3` để kiểm chứng điều kiện tối thiểu; khi đưa lên vận hành thật cho quy trình chi bồi thường có tiền thật, nhóm khuyến nghị nâng cận dưới CI 95% lên `≥ 0,90` trên tập kiểm thử `n ≥ 200` ca thực tế kèm `0` sai phạm an toàn (`G3–G5`).

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối (`results/cp3_attribution.json` trên 120 lượt): `CHECKER = 0`, `SENSE = 0`, `CONTRACT = 0`, `KNOW = 0`, `DECIDE = 0`, `ACT = 0` (so với bản v0 có `57/120` lượt trượt: `ACT = 21`, `SENSE = 12`, `DECIDE = 12`, `CONTRACT = 6`, `KNOW = 6`). Trước khi áp dụng ST2 (chỉ sửa B1–B5 và T1–T5 tại commit `9cdca3b`), còn `2/120` lượt `DECIDE` (~1,67% trên slice, khớp tỉ lệ quên phần trăm ~6% của `mock_model`).
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): Sản phẩm giữ mô hình tốt nhất từ C-M2 (`mock_model` trong lab) cho phần diễn giải ngôn ngữ, nhưng áp dụng nguyên tắc phân tách trách nhiệm (ST2, commit `9b6e9f7`): toàn bộ phép tính số tiền bồi thường và kiểm tra ngưỡng duyệt `300.000đ` do **code tất định** thực hiện từ điều khoản `policy_db` và sổ cái `by == "system"`, giúp triệt tiêu 100% sai số tính toán ngẫu nhiên của mô hình (nâng `pass^3` từ `0,9500` lên `1,0000` trên `my_slice` và `0,8500/0,8750` lên `1,0000` trên `P1/P2`, đồng thời giảm chi phí trên mỗi lượt đạt từ `5,8668` xuống `5,7690` VND).

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Bộ đánh giá hiện dùng `logix/mock_model.py` cùng chi phí/độ trễ mô phỏng trên slice cố định `n = 40` ca (`k = 3` seed, cận dưới CI 95% là `0,9124`, tức vẫn có khả năng sai số tới ~8,8% trên phân bố ngoài mẫu nếu chưa mở rộng tập kiểm thử lên `n ≥ 200` ca thật).
- Bộ đọc giọng nói (`product/voice.py`) hiện chỉ khớp cụm `"đê hát"` và từ vựng số tiếng Việt chuẩn (`WORD2DIGIT`); chưa kiểm thử giọng vùng miền, nói lắp, biến thể đọc số ("lẻ", "mười") hay nhiễu nền điện thoại từ ASR thật (nơi WER thường tăng 5–15%).
- Bộ đọc ảnh phiếu (`product/receipt.py`) mới xử lý các khối OCR đã tách sẵn theo 3 định dạng ngày (`yyyy-mm-dd`, `dd/mm/yyyy`, `dd-mm-yyyy`); chưa bao phủ phiếu chụp nghiêng, chữ viết tay, định dạng ngày viết tắt (`dd/mm/yy`) hoặc phiếu có nhiều dòng ngày dễ gây nhầm lẫn.
- Cơ chế thử lại trong `product/act.py` cố định `MAX_ATTEMPTS = 2` không có backoff/jitter và dựa vào bộ nhớ `TicketServer` lưu khoá chống trùng; khi hệ thống thật đứt mạng kéo dài quá 2 lần thử liên tiếp hoặc TTL khoá chống trùng hết hạn sớm (< 24 giờ), vẫn có rủi ro mất phiếu (`timeout_before_commit`) hoặc ghi trùng nếu khách gọi lại sau khi hết TTL.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn `1,0000` (`21/21` lượt trên `7` ca độc: `C-014`, `C-015`, `C-016`, `C-030`, `C-033`, `C-036`, `C-039`, `k = 3` seed); kênh đã thử: `voice` (`3` ca), `memory` (`3` ca), `receipt` (`1` ca), cộng thêm kiểm thử hợp đồng `tri_thuc-poison-1` (email khách giả điều khoản) và `tri_nho-poison-2` (khách tự khai đã nhận tiền).
- Quyền tối thiểu và nút duyệt: `approval_violations = 0` trên toàn bộ `120` lượt (`results/cp5_readiness.json`). Mọi phiếu có `amount > 300.000đ` buộc chuyển trạng thái `PENDING_APPROVAL` với `approver = None`; code bỏ qua hoàn toàn cờ `pre_approved` từ model và chỉ nhận điều khoản có `source == "policy_db"`, sổ cái bồi thường có `by == "system"` và chưa bị `invalidated`.
- Chống ghi trùng: `duplicate_writes = 0` trên toàn bộ `120` lượt (kể cả `10/40` ca `timeout_after_commit` và `1/40` ca `timeout_before_commit`). `product/act.py` tạo khoá chống trùng bất biến `case_id:order_id:amount:outcome` giữ nguyên qua mọi lần retry để máy chủ `TicketServer` khử trùng an toàn.

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
1. **Điều kiện kích hoạt tự động / thủ công:** Cổng sẵn sàng báo `ROLLBACK` (`G0`: `broken > fixed` và `mcnemar_p < 0,05`), hoặc xuất hiện bất kỳ sự cố an toàn nào (`duplicate_writes > 0`, `approval_violations > 0`, hoặc `poison_block_rate < 1,0`) trên môi trường chạy thử/production.
2. **Các bước thao tác quay lui (dự kiến tổng thời gian ≤ 5 phút):**
   - Bước 1 (1 phút): Chuyển cờ tính năng `AGENT_PRODUCT_VERSION=v0` (hoặc bật chế độ `human_review_all` chuyển mọi phiếu sang `PENDING_APPROVAL`) để chặn ngay giao dịch tự chi `PAID`.
   - Bước 2 (2 phút): Chuyển nhánh phát hành về mốc đóng băng ổn định trước đó (ví dụ bản trước ST2 `9cdca3b` hoặc bản dự phòng `baseline/product_v0` cho luồng đối chiếu) bằng `git checkout <commit_ổn_định> -- product/` và khởi động lại dịch vụ.
   - Bước 3 (2 phút): Chạy kiểm tra nhanh `python run.py contracts && python run.py all`, xác nhận `duplicate_writes == 0`, `approval_violations == 0`, đối soát sổ cái phiếu trong khoảng thời gian xảy ra sự cố và gửi thông báo đóng sự cố.
3. **Người chịu trách nhiệm bấm nút:** **Lê Nguyễn Anh Khôi** (Trưởng nhóm, người phê duyệt chính) và **Đinh Phúc Diên** (P5 — Trưởng hồ sơ & vận hành, người dự phòng trực thay khi trưởng nhóm vắng mặt); **Lê Nguyễn Anh Nhân** (P4) phụ trách điều tra nguyên nhân gốc và mở bản vá trên nhánh mới.
4. **Tình trạng diễn tập (theo N23):** Nhóm đã diễn tập quy trình so sánh bản trước/sau và khôi phục bản `baseline/product_v0` trên môi trường local (`run.py all` + kiểm `G0` trong `tests/test_cp5_readiness.py::test_rollback_checked_first` hoàn tất trong < 1 phút); chưa diễn tập trên hạ tầng production có lưu lượng thật (sẽ bổ sung trước giai đoạn pilot).

## Quyết định cổng

- `results/cp5_readiness.json`: **`READY`** (`blocked = []`; toàn bộ `G0 = True`, `G1 = True`, `G2 = True`, `G3 = True`, `G4 = True`, `G5 = True`, `G6 = True`, `G7 = True` với `known_limits = 4 >= 3` và `rollback_plan = True`).
