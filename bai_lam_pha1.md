# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Hoàng Văn Quân
- **Lớp:** HN_KS25_CNTT2
- **Link repository:**
- **Hệ điều hành (Windows/macOS):** macOS
- **Phiên bản Python (gõ `python --version`):** 

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach_tiem | O(n) | Duyệt qua danh sách khách tiêm |
| loc_trung | O(n) |Duyệt qua danh sách khách tiêm |
| goi_het | O(n) | Duyệt qua danh sách khách tiêm |


## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] huy_tiem
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [x] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1]) 
```


### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
