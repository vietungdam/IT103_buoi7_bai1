from don_thuoc import (
    add_order,
    cancel_order,
    drop_cancelled,
    make_orders,
    merge_duplicates,
    reverse_in_place,
)


def print_orders(orders):
    if not orders:
        print("Danh sach don trong.")
        return
    for idx, order in enumerate(orders, start=1):
        print(f"{idx}. {order[0]} | {order[1]} | {order[2]}")


def main():
    orders = make_orders()
    while True:
        print("\n===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
        print("1. Xem danh sách đơn")
        print("2. Nhận đơn")
        print("3. Hủy đơn")
        print("4. Dọn danh sách")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print_orders(orders)
        elif choice == "2":
            order_id = input("Mã đơn: ").strip()
            amount_str = input("Số tiền: ").strip()
            if not amount_str.isdigit() or int(amount_str) <= 0:
                print("Số tiền không hợp lệ.")
                continue
            ok, msg = add_order(orders, order_id, int(amount_str))
            if ok:
                print(f"Đã nhận đơn {order_id.upper()}.")
            else:
                print("Mã đơn không hợp lệ.")
        elif choice == "3":
            order_id = input("Mã đơn: ").strip()
            cancelled = cancel_order(orders, order_id)
            if cancelled > 0:
                print(f"Đã hủy {cancelled} đơn.")
            else:
                print("Không tìm thấy đơn hợp lệ để hủy.")
        elif choice == "4":
            print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
            sub_choice = input("Chọn thao tác: ").strip()
            if sub_choice == "1":
                removed = drop_cancelled(orders)
                print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
            elif sub_choice == "2":
                merged = merge_duplicates(orders)
                print(f"Đã gộp {merged} đơn trùng. Còn {len(orders)} đơn.")
            elif sub_choice == "3":
                reverse_in_place(orders)
                print("Đã đảo thứ tự danh sách.")
            else:
                print("Thao tác không hợp lệ.")
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
