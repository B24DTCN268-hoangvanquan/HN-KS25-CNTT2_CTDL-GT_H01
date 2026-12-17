# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Hoàng Văn Quân
- **Lớp:** HN_KS25_CNTT2
- **Link repository:** https://github.com/B24DTCN268-hoangvanquan/HN-KS25-CNTT2_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://share.gemini.google/8kYLlunJOqb

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Dán kết quả vào đây – xoá dòng này)

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(Dán toàn bộ kết quả vào đây – xoá dòng này)

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng| |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng |Đúng| |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới |Đúng| |
| TH4. Mã tiêm chủng không có trong hàng |Đúng| |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) | |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) | |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

(Viết 1-2 câu – xoá dòng này)
