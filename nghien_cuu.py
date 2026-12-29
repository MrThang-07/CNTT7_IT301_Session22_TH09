"""Nghiên cứu mở rộng: dựng mảng cộng dồn bằng itertools.accumulate. Chạy: python nghien_cuu.py"""
import random
import timeit
from itertools import accumulate

from san_luong import build_prefix


def build_prefix_accumulate(output):
    """Cùng kết quả với build_prefix; initial=0 đặt số 0 ở đầu (Python 3.8 trở lên)."""
    return list(accumulate(output, initial=0))


def main():
    """Kiểm tra hai cách cho cùng kết quả rồi đo, lấy lần nhanh nhất trong 7 lần."""
    rng = random.Random(22)
    print("n | tự viết (ms) | accumulate (ms) | tỉ lệ")
    for size in (10_000, 100_000, 1_000_000):
        output = [rng.randint(0, 400) for _ in range(size)]
        assert build_prefix(output) == build_prefix_accumulate(output)
        own = min(timeit.repeat(lambda: build_prefix(output), number=1, repeat=7)) * 1000
        lib = min(timeit.repeat(lambda: build_prefix_accumulate(output), number=1, repeat=7)) * 1000
        print("n=%d | %.2f | %.2f | %.1f lần" % (size, own, lib, own / lib))


if __name__ == "__main__":
    main()
