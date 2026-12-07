def make_orders():
    return [
        ["PC1001", "MOI", 120000],
        ["PC1002", "HUY", 85000],
        ["PC1003", "MOI", 200000],
        ["PC1003", "MOI", 200000],
        ["PC1004", "HUY", 50000],
        ["PC1005", "MOI", 150000],
        ["PC1005", "MOI", 150000],
        ["PC1005", "MOI", 150000],
        ["PC1006", "MOI", 90000],
    ]


def is_valid_order_id(order_id):
    if not isinstance(order_id, str):
        return False
    normalized = order_id.strip().upper()
    if len(normalized) != 6:
        return False
    if not normalized.startswith("PC"):
        return False
    return normalized[2:].isdigit()


def add_order(orders, order_id, amount):
    normalized_id = order_id.strip().upper()
    if not is_valid_order_id(normalized_id):
        return False, "Ma don khong hop le (phai co dang PC + 4 chu so)."
    if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
        return False, "So tien phai la so nguyen duong."
    orders.append([normalized_id, "MOI", amount])
    return True, f"Da nhan don {normalized_id} ({amount}d)."


def cancel_order(orders, order_id):
    normalized_id = order_id.strip().upper()
    if not is_valid_order_id(normalized_id):
        return 0
    cancelled_count = 0
    for order in orders:
        if order[0] == normalized_id and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1
    return cancelled_count


def compact(orders):
    write_idx = 0
    assignments = 0
    for read_idx in range(len(orders)):
        if orders[read_idx][1] == "MOI":
            if write_idx != read_idx:
                orders[write_idx] = orders[read_idx]
                assignments += 1
            write_idx += 1
    removed_count = len(orders) - write_idx
    del orders[write_idx:]
    return removed_count, assignments


def drop_cancelled(orders):
    removed_count, _ = compact(orders)
    return removed_count


def merge_duplicates(orders):
    total = len(orders)
    if total <= 1:
        return 0
    write_idx = 1
    for read_idx in range(1, total):
        if orders[read_idx][0] != orders[write_idx - 1][0]:
            if write_idx != read_idx:
                orders[write_idx] = orders[read_idx]
            write_idx += 1
    merged_count = total - write_idx
    del orders[write_idx:]
    return merged_count


def reverse_in_place(orders):
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
