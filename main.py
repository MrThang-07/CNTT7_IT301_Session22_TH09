"""Chương trình menu dòng lệnh báo cáo sản lượng Vinamilk. Chạy: python main.py"""
from san_luong import make_output, parse_requests, fast_report, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINAMILK - BÁO CÁO SẢN LƯỢNG THEO NGÀY =====")
    print("1. Xem sản lượng từng ngày")
    print("2. Chạy loạt yêu cầu")
    print("3. Đo bản cũ và bản mới")
    print("4. Thoát")


def show_result(request, result):
    """Có sẵn. In kết quả của một yêu cầu."""
    if request[0] == "T":
        print("Ngày %d đến %d: %d nghìn hộp" % (request[1], request[2], result))
    else:
        print("Kỳ %d ngày cao nhất: ngày %d đến %d, %d nghìn hộp" % (request[1], result[0], result[0] + request[1] - 1, result[1]))


def main():
    """Vòng lặp menu dùng fast_report; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    output = make_output()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                for day, amount in enumerate(output, start=1):
                    print("Ngày %d: %d nghìn hộp" % (day, amount))
                print("Có %d ngày" % len(output))
            elif choice == "2":
                text = input("Các yêu cầu (T a b hoặc K k, cách nhau bởi ;): ")
                # đọc và kiểm tra hết trước khi chạy
                requests = parse_requests(text, len(output))
                for request, result in zip(requests, fast_report(output, requests)):
                    show_result(request, result)
                print("Đã chạy %d yêu cầu" % len(requests))
            elif choice == "3":
                print("n | bản cũ (ms) | bản mới (ms)")
                for size, slow_ms, fast_ms in benchmark():
                    print("n=%d | %.1f | %.2f" % (size, slow_ms, fast_ms))
            elif choice == "4":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print("Lỗi: %s" % error)
        except (EOFError, KeyboardInterrupt):
            # hết dữ liệu nhập hoặc bấm Ctrl+C: thoát êm, không in traceback
            print()
            print("Tạm biệt!")
            break


if __name__ == "__main__":
    main()
