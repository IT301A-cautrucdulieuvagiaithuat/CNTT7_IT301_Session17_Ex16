"""Giá trung vị của tuyến từ hai kênh bán vé FUTA: hai giải pháp."""


def median_v1(a, b):
    """Trung vị của mọi giá trong hai list đã xếp tăng dần a, b (tổng số giá >= 1); không sửa a, b."""
    total = len(a) + len(b)
    middle = total // 2
    i = j = 0
    previous = current = None

    for _ in range(middle + 1):
        previous = current
        if i < len(a) and (j >= len(b) or a[i] <= b[j]):
            current = a[i]
            i += 1
        else:
            current = b[j]
            j += 1

    if total % 2:
        return current
    return (previous + current) / 2


def median_v2(a, b):
    """Như median_v1 nhưng làm theo cách khác."""
    if not a:
        return median_v1(a, b)
    if not b:
        return median_v1(a, b)

    if len(a) > len(b):
        a, b = b, a

    total = len(a) + len(b)
    left = 0
    right = len(a)
    half = (total + 1) // 2

    while left <= right:
        i = (left + right) // 2
        j = half - i

        a_left = a[i - 1] if i > 0 else None
        a_right = a[i] if i < len(a) else None
        b_left = b[j - 1] if j > 0 else None
        b_right = b[j] if j < len(b) else None

        if a_left is not None and b_right is not None and a_left > b_right:
            right = i - 1
        elif b_left is not None and a_right is not None and b_left > a_right:
            left = i + 1
        else:
            if total % 2:
                return max(v for v in (a_left, b_left) if v is not None)
            left_max = max(v for v in (a_left, b_left) if v is not None)
            right_min = min(v for v in (a_right, b_right) if v is not None)
            return (left_max + right_min) / 2

    raise ValueError("Hai danh sách không hợp lệ")


def median_line(a, b):
    """Dòng hiển thị giá trung vị, dùng giải pháp đã chọn."""
    if not a and not b:
        return "Không có dữ liệu giá"

    value = median_v2(a, b)
    return f"Giá trung vị: {value:g} nghìn"


if __name__ == "__main__":
    app = [250, 260, 290, 310]
    agency = [240, 275, 280]
    print(median_v1(app, agency), median_v2(app, agency), "|", median_line(app, agency))
    print(median_line(app, agency + [300]))
    print(median_line([], [270]), "|", median_line([], []))
    print("Dữ liệu gốc:", app, agency)
