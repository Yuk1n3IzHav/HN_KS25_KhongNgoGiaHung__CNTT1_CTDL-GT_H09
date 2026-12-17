# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:*Khổng Ngô Gia Hưng*
- **Lớp:*CNTT1*
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):*ChatGPT*
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:*https://chatgpt.com/c/6b234d9c-d150-83ec-967d-54ef45c8d5cd*

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(.venv) PS C:\Users\Admin\Documents\HN_KS25_CNTT1_CTDL-GT_H09\starter-kit\vaxpoint> python -m pytest -q test_roi_hang.py
..                                                          [100%]
2 passed in 0.02s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")                                                                           
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng| Không có. Hàm trả về False, hàng vẫn rỗng, head và tail đều bằng None.|
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng |Đúng | 	
Không có. Hàm trả về True, đồng thời cập nhật head = None, tail = None và size = 0.|
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng|Không có. Sau khi khách cuối rời hàng, tail được cập nhật về nút cuối mới. Khi thêm khách mới, hàng hoạt động bình thường. |
| TH4. Mã tiêm chủng không có trong hàng | Đúng| Không có. Hàm trả về False, danh sách khách tiêm không thay đổi.|

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | | |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | | |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

(Viết 1-2 câu – xoá dòng này)
