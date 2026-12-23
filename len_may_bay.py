"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    err_msg = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    if not isinstance(text, str):
        raise ValueError(err_msg)
    cleaned = text.strip().upper()
    if len(cleaned) < 2:
        raise ValueError(err_msg)
    letter = cleaned[-1]
    row_text = cleaned[:-1]
    if letter not in ("A", "B", "C", "D", "E", "F"):
        raise ValueError(err_msg)
    if not row_text.isdigit():
        raise ValueError(err_msg)
    row = int(row_text)
    if not (1 <= row <= 40):
        raise ValueError(err_msg)
    return (row, letter)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    err_msg = "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    if not isinstance(name, str):
        raise ValueError(err_msg)
    cleaned = name.strip().lower()
    mapping = {
        "hỗ trợ đặc biệt": 0,
        "skyboss": 1,
        "thường": 2,
    }
    if cleaned not in mapping:
        raise ValueError(err_msg)
    return mapping[cleaned]


def _normalize_group(name):
    """Trả tên nhóm chuẩn theo GROUPS."""
    rank = group_rank(name)
    return GROUPS[rank]


def _validate_ticket(ticket):
    """Kiểm tra mã vé dạng VJ + 4 chữ số; trả mã viết hoa."""
    err_msg = "Mã vé phải có dạng VJ và 4 chữ số"
    if not isinstance(ticket, str):
        raise ValueError(err_msg)
    cleaned = ticket.strip().upper()
    if len(cleaned) != 6 or not cleaned.startswith("VJ") or not cleaned[2:].isdigit():
        raise ValueError(err_msg)
    return cleaned


def _passenger_key(passenger):
    """Khóa xếp: (hạng nhóm tăng dần, -hàng ghế giảm dần, chữ ghế tăng dần)."""
    _, group, seat = passenger
    row, letter = parse_seat(seat)
    return (group_rank(group), -row, letter)


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    clean_ticket = _validate_ticket(ticket)
    clean_group = _normalize_group(group)
    row, letter = parse_seat(seat)
    clean_seat = f"{row}{letter}"

    for p_ticket, _, p_seat in passengers:
        if p_ticket.strip().upper() == clean_ticket:
            raise ValueError(f"Hành khách đã check-in: {clean_ticket}")
        p_row, p_letter = parse_seat(p_seat)
        if f"{p_row}{p_letter}" == clean_seat:
            raise ValueError(f"Ghế {clean_seat} đã có người")

    passengers.append([clean_ticket, clean_group, clean_seat])
    return clean_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Chép từng phần tử để không làm đổi danh sách gốc
    copied = [[p[0], p[1], p[2]] for p in passengers]
    for i in range(1, len(copied)):
        current = copied[i]
        current_key = _passenger_key(current)
        j = i - 1
        while j >= 0 and _passenger_key(copied[j]) > current_key:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = current
    return copied


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    cleaned = k_text.strip() if isinstance(k_text, str) else ""
    if not cleaned.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {n}")
    k = int(cleaned)
    if k < 1 or k > n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    ordered = boarding_order(passengers)
    invited = ordered[:k]
    invited_tickets = [p[0] for p in invited]

    # Xóa đúng các khách đã mời khỏi danh sách gốc (giữ nguyên các khách còn lại)
    for ticket in invited_tickets:
        for idx, p in enumerate(passengers):
            if p[0] == ticket:
                passengers.pop(idx)
                break

    return invited_tickets