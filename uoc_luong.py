"""Ước lượng thời gian chạy báo cáo đêm của Shopee từ độ phức tạp."""

SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]


def normalize(complexity):
    """Trả về độ phức tạp ở dạng chuẩn trong SUPPORTED, hoặc None nếu không hỗ trợ (xem đề, mục 2.1)."""
    compact = "".join(complexity.split())
    if compact.startswith("o"):
        compact = "O" + compact[1:]
    compact = compact.replace("N", "n").replace("²", "^2")

    for supported in SUPPORTED:
        if compact == supported.replace(" ", ""):
            return supported
    return None


def halvings(n):
    """Có sẵn: trả về số lần chia đôi n (lấy phần nguyên) cho đến khi còn 1, như bài đọc Lesson 02."""
    count = 0
    while n > 1:                  # mỗi lượt n giảm một nửa: O(log n) lượt
        n = n // 2
        count += 1
    return count


def estimate_steps(complexity, n):
    """Trả về số bước ước lượng (ít nhất 1), hoặc None nếu độ phức tạp không hỗ trợ hoặc n không dương (xem đề, mục 2.2)."""
    normalized = normalize(complexity)
    if normalized is None or n <= 0:
        return None

    # Tính số bước bằng công thức, không chạy báo cáo để đếm từng bước.
    if normalized == "O(1)":
        return 1
    if normalized == "O(n)":
        return n
    if normalized == "O(n^2)":
        return n * n

    # Chỉ hai lớp có log cần gọi halvings, với O(log n) lượt chia.
    steps = halvings(n)
    if normalized == "O(n log n)":
        steps *= n
    return max(1, steps)


def growth_ratio(complexity, n1, n2):
    """Trả về số lần tăng số bước khi n tăng từ n1 lên n2, làm tròn 1 chữ số thập phân, hoặc None (xem đề, mục 2.3)."""
    first_steps = estimate_steps(complexity, n1)
    second_steps = estimate_steps(complexity, n2)
    if first_steps is None or second_steps is None:
        return None
    return round(second_steps / first_steps, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    """Trả về thông báo báo cáo có chạy kịp trong khung giờ không (xem đề, mục 2.4)."""
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    steps = estimate_steps(complexity, n)
    if steps is None:
        return f"Không hỗ trợ độ phức tạp {complexity.strip()}."

    allowed_steps = steps_per_second * seconds
    if steps <= allowed_steps:
        return f"Kịp: cần khoảng {steps} bước, khung giờ cho phép {allowed_steps} bước."
    return f"Không kịp: cần khoảng {steps} bước, vượt {steps - allowed_steps} bước."


if __name__ == "__main__":
    for c in SUPPORTED:
        print(f"{c:10s} n = 1.000.000:", estimate_steps(c, 1000000))
    print("Tăng khi n từ 1.000 lên 10.000, O(n^2):", growth_ratio("O(n^2)", 1000, 10000))
    print("Tăng khi n từ 1.000 lên 10.000, O(log n):", growth_ratio("o(log N)", 1000, 10000))
    print("O(n log n) với n = 1:", estimate_steps("O(n log n)", 1))
    print(fits_window("O(n log n)", 2000000, 10000000, 7200))
    print(fits_window("O(n²)", 2000000, 10000000, 7200))
    print(fits_window("O(2^n)", 50, 10000000, 7200))
    print(fits_window("O(n)", 0, 10000000, 7200))
