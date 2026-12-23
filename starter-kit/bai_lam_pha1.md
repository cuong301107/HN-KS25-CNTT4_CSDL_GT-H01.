# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên: Lưu Mạnh Cường**
- **Lớp: KS25-CNTT4**
- **Link repository:https://github.com/cuong301107/HN-KS25-CNTT4_CSDL_GT-H01..git**
- **Hệ điều hành (Windows/macOS): window**
- **Phiên bản Python (gõ `python --version`):Python 3.14.2**

## 4.1. Phân tích độ phức tạp

| Hàm            | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                        |
| -------------- | -------------------------------- | -------------------------------------------------------------------------------------- |
| tim_khach_tiem | O(N)                             | có 1 vòng lặp chạy bằng chiều dài danh sách khách tiêm                                 |
| loc_trung      | O(N)                             | hàm sử dụng 1 vòng lặp qua danh danh sách tiêm                                         |
| goi_het        | O(N)                             | hàm có một vòng lặp bằng chiều dài của "ds_cho", mỗi lần lấy phần tử đầu, cuối là 0(1) |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [ ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ ] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ ] huy_tiem
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ ] hoan_tac đẩy thao tác vào \_lam_lai
- [ ] lam_lai
- [ ] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
ADGHHGDA
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

```text
vì chuỗi chỉ còn 1 lí tự nên mã đối xứng có đội dài chẵn ( ví dụ như : ADGHHGDA ) sẽ bị cắt đôi nhiều lần khiến đến rỗng, do đó báo indexError
```
