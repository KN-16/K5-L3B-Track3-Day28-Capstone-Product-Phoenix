# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: Phoenix
- Mã nhóm (ghi giống hệt trong `TEAM.txt`): PHOENIX

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Lê Nguyễn Anh Khôi (Trưởng nhóm · MSHV đầy đủ: 2A202603755) | 202603755 | P1, P3 | Nhánh `feat/khoi-cp0-cp1-cp2-cp3`: CP0 (`TEAM.md`, `TEAM.txt`, `gen-data`, 5 dự đoán), CP1 (`starter/contracts.py`), CP2 (`starter/full_chain.py`), CP3 (`starter/attribution.py`, tag `quyloi-d28`) |
| Lê Nguyễn Anh Nhân (Thành viên · MSHV đầy đủ: 2A202603838) | 202603838 | P4, P2 | Nhánh `feat/nhan-cp4-fixes-st2`: kiểm đầu vào sau `quyloi-d28`, CP4 (`starter/compare.py`, sửa B1–B5 mỗi lỗi một commit và ca biên T1–T5 trong `product/`), mở rộng ST2 |
| Đinh Phúc Diên (Thành viên · MSHV đầy đủ: 2A202603876) | 202603876 | P5 | Nhánh `feat/dien-cp5-cp6-stretch`: kiểm đầu vào sau CP4, CP5 (`starter/readiness.py`, `READINESS.md`), mở rộng ST1, CP6 (`DEMO_SCRIPT.md`, hoàn thiện hồ sơ, tổng kiểm định và tag `nop-d28`) |

| Mã | Vai | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng hợp đồng | CP1 (15–55′) | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc |
| P2 | Trưởng đo | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI |
| P3 | Trưởng quy lỗi | CP3 (90–125′) | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa |
| P4 | Trưởng sửa sản phẩm | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi |
| P5 | Trưởng hồ sơ và demo, điều phối | CP0, CP5, CP6 | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Nhóm 4 người: P2 kiêm P5. Nhóm 3 người: P1 kiêm P3, P2 kiêm P5. Ở CP4, cả nhóm cùng đọc bảng quy lỗi; P4 sửa, một người khác đọc lại diff trước khi commit.

Điền tệp này trước phút 15. Cột MSHV chỉ ghi chữ số: `submit-check` dùng nó để tìm `submission/INDIVIDUAL/<MSHV>.md` của từng người, và chữ số cuối chọn lát cắt phân tích cá nhân.
