"""Báo cáo sản lượng theo ngày của nhà máy Vinamilk: bản cũ cộng lại từng ngày, bản mới dùng mảng cộng dồn."""
import random
import timeit


def make_output():
    """Có sẵn. Sản lượng mỗi ngày (nghìn hộp) của một dây chuyền, ngày 1 là phần tử đầu."""
    return [320, 340, 310, 0, 280, 360, 390, 370, 150, 330, 390, 340]


def slow_total(output, first, last):
    """Có sẵn. Bản cũ: tổng sản lượng từ ngày first đến ngày last (từ 1, gồm hai đầu), cộng từng ngày."""
    total = 0
    for day in range(first, last + 1):
        total += output[day - 1]
    return total


def slow_best(output, k):
    """Có sẵn. Bản cũ: (ngày bắt đầu, tổng) của k ngày liên tiếp có sản lượng cao nhất, bằng nhau chọn kỳ sớm nhất."""
    best = None
    for start in range(1, len(output) - k + 2):
        total = slow_total(output, start, start + k - 1)
        if best is None or total > best[1]:
            best = (start, total)
    return best


def slow_report(output, requests):
    """Có sẵn. Bản cũ: trả list kết quả cho các yêu cầu ("T", first, last) hoặc ("K", k)."""
    results = []
    for request in requests:
        if request[0] == "T":
            results.append(slow_total(output, request[1], request[2]))
        else:
            results.append(slow_best(output, request[1]))
    return results


def parse_requests(text, days):
    """text dạng "T 3 7; K 4": trả list yêu cầu ("T", first, last) với 1 <= first <= last <= days, hoặc ("K", k) với 1 <= k <= days. Rỗng thì báo lỗi; yêu cầu thứ m sai thì báo kèm số thứ tự và chuỗi đã nhập."""
    requests = []
    # bỏ các đoạn rỗng (ví dụ ";;") rồi mới đánh số thứ tự yêu cầu
    pieces = [piece.strip() for piece in text.split(";") if piece.strip()]
    if not pieces:
        raise ValueError("Chưa nhập yêu cầu nào")
    for order, piece in enumerate(pieces, start=1):
        words = piece.split()
        kind = words[0].upper()
        numbers = words[1:]
        # isdecimal() loại chữ lạ và số âm nên int() bên dưới không bao giờ lỗi
        all_numbers = all(word.isdecimal() for word in numbers)
        if kind == "T" and len(numbers) == 2 and all_numbers:
            first, last = int(numbers[0]), int(numbers[1])
            if 1 <= first <= last <= days:
                requests.append(("T", first, last))
                continue
        elif kind == "K" and len(numbers) == 1 and all_numbers:
            k = int(numbers[0])
            if 1 <= k <= days:
                requests.append(("K", k))
                continue
        # một yêu cầu sai thì bỏ cả loạt
        raise ValueError("Yêu cầu thứ %d không hợp lệ: %s" % (order, piece))
    return requests


def build_prefix(output):
    """Mảng cộng dồn có số 0 ở đầu."""
    # prefix[i] là tổng sản lượng của i ngày đầu
    prefix = [0]
    total = 0
    for amount in output:
        total += amount
        prefix.append(total)
    return prefix


def fast_total(prefix, first, last):
    """Bản mới: cùng kết quả với slow_total, bằng một phép trừ."""
    return prefix[last] - prefix[first - 1]


def fast_best(prefix, k):
    """Bản mới: cùng kết quả với slow_best (kể cả quy tắc chọn kỳ sớm nhất), mỗi kỳ một phép trừ."""
    best_start, best_total = 1, prefix[k] - prefix[0]
    for start in range(2, len(prefix) - k + 1):
        total = prefix[start + k - 1] - prefix[start - 1]
        # chỉ thay khi LỚN HƠN HẲN, nên bằng nhau vẫn giữ kỳ sớm nhất
        if total > best_total:
            best_start, best_total = start, total
    return best_start, best_total


def fast_report(output, requests):
    """Bản mới: cùng kết quả với slow_report; mảng cộng dồn chỉ dựng MỘT lần cho cả loạt yêu cầu."""
    prefix = build_prefix(output)  # dựng một lần, dùng cho mọi yêu cầu
    results = []
    for request in requests:
        if request[0] == "T":
            results.append(fast_total(prefix, request[1], request[2]))
        else:
            results.append(fast_best(prefix, request[1]))
    return results


def benchmark(sizes=(2000, 4000, 8000), count=200):
    """Có sẵn. Mỗi n một dòng (n, ms bản cũ, ms bản mới) cho cùng count yêu cầu "T" ngẫu nhiên và 2 yêu cầu "K"; hạt giống 22."""
    rows = []
    for size in sizes:
        rng = random.Random(22)
        output = [rng.randint(0, 400) for _ in range(size)]
        requests = [("K", size // 4), ("K", size // 2)]
        for _ in range(count):
            a, b = rng.randint(1, size), rng.randint(1, size)
            requests.append(("T", min(a, b), max(a, b)))
        rows.append((size, timeit.timeit(lambda: slow_report(output, requests), number=1) * 1000,
                     timeit.timeit(lambda: fast_report(output, requests), number=1) * 1000))
    return rows
