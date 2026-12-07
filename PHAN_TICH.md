# PHÂN TÍCH VÀ THIẾT KẾ - HỆ THỐNG DỌN DANH SÁCH ĐƠN THUỐC ONLINE PHARMACITY

## 1. Phân tích Input / Output và Xử lý Bẫy dữ liệu (Edge Cases)

### Chức năng 1: Xem danh sách đơn
* **Input:** Danh sách `orders` hiện tại (`list[list]`), mỗi phần tử có dạng `[ma_don, trang_thai, so_tien]`.
* **Output:** Hiển thị từng đơn hàng theo thứ tự hiện tại trong danh sách (kèm số thứ tự, mã đơn, trạng thái, số tiền).
* **Xử lý bẫy:**
  * *Danh sách rỗng (`len(orders) == 0`):* In thông báo danh sách trống, không gây lỗi chỉ số.

### Chức năng 2: Nhận đơn
* **Input:**
  * `ma_don` (chuỗi): Phải bắt đầu bằng `PC` (hoặc `pc` -> chuẩn hóa thành `PC`) theo sau là đúng 4 chữ số (ví dụ: `PC1010`).
  * `so_tien` (số nguyên): Phải là số nguyên dương (`> 0`).
* **Output:** Thêm `[ma_don, "MOI", so_tien]` vào cuối danh sách `orders` và in thông báo nhận đơn thành công.
* **Xử lý bẫy:**
  * *Mã đơn sai định dạng* (không đủ 6 ký tự, không bắt đầu bằng `PC`, 4 ký tự sau không phải số): Từ chối thêm, báo lỗi đúng thông báo đề bài và không làm dừng chương trình.
  * *Số tiền không hợp lệ* (chứa chữ cái, số âm, bằng 0, số thực): Từ chối thêm, báo lỗi nhập liệu.

### Chức năng 3: Hủy đơn
* **Input:** `ma_don` (chuỗi, chuẩn hóa in hoa).
* **Output:** Duyệt toàn bộ danh sách, chuyển trạng thái của **tất cả** các đơn có mã trùng khớp và đang ở trạng thái `"MOI"` sang `"HUY"`. In `Đã hủy <k> đơn.` (với `k >= 1`).
* **Xử lý bẫy:**
  * *Mã đơn không tồn tại* hoặc *tất cả đơn mang mã đó đều đã ở trạng thái `"HUY"`*: Không thay đổi dữ liệu, in thông báo không tìm thấy đơn hợp lệ để hủy (đúng theo quy định của `kiem_tra.py`).

### Chức năng 4: Dọn danh sách (Menu phụ)
* **4.1. Bỏ đơn hủy (`drop_cancelled` / `compact`):**
  * *Input:* `orders`.
  * *Output:* Loại bỏ tại chỗ các đơn có `trang_thai == "HUY"`, giữ nguyên thứ tự tương đối của các đơn `"MOI"`. In `Đã bỏ <k> đơn hủy. Còn <n> đơn.`.
  * *Bẫy:* Danh sách rỗng hoặc không có đơn hủy (`k = 0`) -> vẫn in `Đã bỏ 0 đơn hủy. Còn <n> đơn.`, không lỗi.
* **4.2. Gộp đơn trùng liền nhau (`merge_duplicates`):**
  * *Input:* `orders`.
  * *Output:* Các đơn đứng **liền kề nhau** có cùng `ma_don` được gộp thành 1 đơn (giữ lại đơn đầu tiên của mỗi nhóm trùng). In `Đã gộp <k> đơn trùng. Còn <n> đơn.`.
  * *Bẫy:* Các đơn trùng nhưng không liền nhau (ví dụ: `A, B, A`) **không** bị gộp. Danh sách 0 hoặc 1 phần tử giữ nguyên (`k = 0`).
* **4.3. Đảo thứ tự (`reverse_in_place`):**
  * *Input:* `orders`.
  * *Output:* Đảo ngược thứ tự các phần tử trong `orders` bằng kỹ thuật hai con trỏ (`left`, `right`). In `Đã đảo thứ tự danh sách.`.
  * *Bẫy:* Danh sách rỗng hoặc có 1 đơn -> vòng lặp `while left < right` không chạy, giữ nguyên danh sách, không lỗi.

### Chức năng 5 & Điều hướng Menu
* Nhập lựa chọn menu chính ngoài `1..5` hoặc menu phụ ngoài `1..3` (kể cả chữ cái, ký tự đặc biệt, rỗng): Báo lỗi lựa chọn không hợp lệ và lặp lại menu, tuyệt đối không văng ngoại lệ (`ValueError`).

---

## 2. Luồng chương trình (Mã giả)

```text
HÀM compact(orders):
    write_idx <- 0
    assignments <- 0
    FOR read_idx FROM 0 TO len(orders) - 1:
        IF orders[read_idx][1] == "MOI":
            IF write_idx != read_idx: // Hoặc gán trực tiếp theo yêu cầu đếm số lần gán
                orders[write_idx] <- orders[read_idx]
                assignments <- assignments + 1
            write_idx <- write_idx + 1
    removed_count <- len(orders) - write_idx
    del orders[write_idx:]
    RETURN removed_count, assignments

HÀM merge_duplicates(orders):
    IF len(orders) <= 1:
        RETURN 0
    write_idx <- 1
    FOR read_idx FROM 1 TO len(orders) - 1:
        IF orders[read_idx][0] != orders[write_idx - 1][0]:
            IF write_idx != read_idx:
                orders[write_idx] <- orders[read_idx]
            write_idx <- write_idx + 1
    merged_count <- len(orders) - write_idx
    del orders[write_idx:]
    RETURN merged_count

HÀM reverse_in_place(orders):
    left <- 0
    right <- len(orders) - 1
    WHILE left < right:
        temp <- orders[left]
        orders[left] <- orders[right]
        orders[right] <- temp
        left <- left + 1
        right <- right - 1
```

---

## 3. Chạy tay hàm `compact` trên 9 đơn mẫu

Giả sử danh sách `make_orders()` gồm 9 đơn theo thứ tự:
* `0`: `["PC1001", "MOI", 120000]`
* `1`: `["PC1002", "HUY", 85000]`
* `2`: `["PC1003", "MOI", 200000]`
* `3`: `["PC1003", "MOI", 200000]`
* `4`: `["PC1004", "HUY", 50000]`
* `5`: `["PC1005", "MOI", 150000]`
* `6`: `["PC1005", "MOI", 150000]`
* `7`: `["PC1005", "MOI", 150000]`
* `8`: `["PC1006", "MOI", 90000]`

*(Lưu ý: Tùy quy ước gán `orders[write_idx] = orders[read_idx]` luôn thực hiện khi gặp `"MOI"` hay chỉ gán khi `write_idx != read_idx`, dưới đây trình bày theo chuẩn gán mỗi khi gặp phần tử hợp lệ `orders[write_idx] = orders[read_idx]`)*:

| Bước (`read_idx`) | Phần tử đang xét | Trạng thái | `write_idx` trước | Hành động & Gán | `write_idx` sau | Số lần gán tích lũy |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: |
| **0** | `PC1001` | `MOI` | 0 | `orders[0] = orders[0]` | 1 | 1 |
| **1** | `PC1002` | `HUY` | 1 | Bỏ qua (không ghi) | 1 | 1 |
| **2** | `PC1003` | `MOI` | 1 | `orders[1] = orders[2]` | 2 | 2 |
| **3** | `PC1003` | `MOI` | 2 | `orders[2] = orders[3]` | 3 | 3 |
| **4** | `PC1004` | `HUY` | 3 | Bỏ qua (không ghi) | 3 | 3 |
| **5** | `PC1005` | `MOI` | 3 | `orders[3] = orders[5]` | 4 | 4 |
| **6** | `PC1005` | `MOI` | 4 | `orders[4] = orders[6]` | 5 | 5 |
| **7** | `PC1005` | `MOI` | 5 | `orders[5] = orders[7]` | 6 | 6 |
| **8** | `PC1006` | `MOI` | 6 | `orders[6] = orders[8]` | 7 | 7 |

* **Kết thúc vòng lặp:** `write_idx = 7`, tổng số lần gán = `7` (nếu tối ưu bỏ qua tự gán tại `read_idx == 0` thì số lần gán = `6`).
* **Cắt đuôi:** Thực hiện `del orders[7:]` để xóa 2 phần tử thừa ở cuối (`index 7, 8`).
* **Kết quả cuối cùng (7 đơn):** `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006]`.

---

## 4. So sánh hiệu năng: `remove()` trong vòng lặp vs. Dồn tại chỗ (Two Pointers)

Giả sử danh sách có $N = 200.000$ đơn hàng, trong đó có $K = 100.000$ đơn hủy phân bố đều.

| Tiêu chí | Dùng `orders.remove(item)` trong vòng lặp | Dồn tại chỗ (2 chỉ số `read_idx`, `write_idx`) |
| :--- | :--- | :--- |
| **Cơ chế hoạt động** | Mỗi lần xóa 1 phần tử ở vị trí $i$, Python phải tìm kiếm tuyến tính từ đầu list, sau đó dịch chuyển toàn bộ $N - i - 1$ phần tử phía sau lên trước 1 ô. | Duyệt mảng đúng 1 lượt từ trái sang phải. Mỗi phần tử `"MOI"` được chép thẳng về vị trí `write_idx` một lần duy nhất. |
| **Số phần tử bị dịch / gán** | $pprox \sum_{j=1}^{K} (N - j) pprox rac{N^2}{4} pprox 10^{10}$ phép dịch chuyển. | Tối đa $N - K = 100.000$ phép gán. |
| **Độ phức tạp thời gian** | $O(N^2)$ — Với $N = 200.000$, mất hàng chục giây đến hàng phút (gây treo hệ thống). | $O(N)$ — Với $N = 200.000$, hoàn thành trong khoảng $0.01 - 0.03$ giây (dưới giới hạn 2 giây). |
| **Độ phức tạp không gian** | $O(1)$ (tại chỗ). | $O(1)$ (tại chỗ, không cấp phát danh sách mới). |

### Vì sao lệnh `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được?
* Trong Python, `list` được cài đặt dưới dạng **mảng động (Dynamic Array)** chứa các con trỏ tham chiếu tới phần tử.
* Khi thực hiện `del orders[k:]`, ta đang cắt bỏ phần đuôi tính từ chỉ số `k` đến hết danh sách (`len(orders)`). Vì phía sau phần bị cắt **không còn phần tử nào cần giữ lại**, Python không phải dịch chuyển bất kỳ phần tử nào lên lấp chỗ trống.
* Thao tác này chỉ cần giảm kích thước logic (`ob_size`) của mảng động và giải phóng tham chiếu của $N - k$ phần tử ở cuối, tốn chi phí $O(N - k) \le O(N)$ thực hiện **đúng một lần duy nhất** sau vòng lặp, giữ nguyên độ phức tạp tổng thể là $O(N)$.
