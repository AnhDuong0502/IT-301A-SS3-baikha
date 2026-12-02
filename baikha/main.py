from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    sub_choice = input("Chọn cách xem: ").strip()
    if sub_choice == "1":
        balances = running_balances(book)
        for tx, bal in zip(book, balances):
            print(f"{format_tx(tx)} | số dư {money(bal)}")
    elif sub_choice == "2":
        raw_k = input("Số giao dịch: ").strip()
        try:
            k = int(raw_k)
        except ValueError:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        if k <= 0:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        recent = book[-k:]
        for tx in reversed(recent):
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    kind_text = input("Loại (THU/CHI): ")
    amount_text = input("Số tiền (đồng): ")
    try:
        added = add_tx(book, kind_text, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    print(f"Đã ghi {added[0]}. Số dư: {money(balance(book))}")


def report_menu(book):
    print("1. Tổng thu chi  2. Top 3 khoản chi lớn nhất")
    sub_choice = input("Chọn báo cáo: ").strip()
    if sub_choice == "1":
        total_in, total_out, final_bal = totals(book)
        print(f"Tổng thu: {money(total_in)} | Tổng chi: {money(total_out)} | Số dư: {money(final_bal)}")
    elif sub_choice == "2":
        top = top_expenses(book, 3)
        if not top:
            print("Chưa có khoản chi nào.")
            return
        for idx, tx in enumerate(top, start=1):
            print(f"{idx}. {format_tx(tx)}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    rows = benchmark(SIZES)
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    prev_ms = None
    for n, ms, byte_size in rows:
        if prev_ms is None:
            print(f"{n} | {ms:.2f} | {byte_size}")
        else:
            ratio = ms / prev_ms if prev_ms > 0 else 0.0
            print(f"{n} | {ms:.2f} (x{ratio:.1f}) | {byte_size}")
        prev_ms = ms


def main():
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(book)
        elif choice == "2":
            add_menu(book)
        elif choice == "3":
            report_menu(book)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
