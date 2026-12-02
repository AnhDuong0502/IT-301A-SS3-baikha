import sys
import timeit

OPENING = 2000000
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    current = OPENING
    for _, kind, amount in book:
        if kind == "THU":
            current += amount
        else:
            current -= amount
    return current


def running_balances(book):
    result = []
    current = OPENING
    for _, kind, amount in book:
        if kind == "THU":
            current += amount
        else:
            current -= amount
        result.append(current)
    return result


def next_code(book):
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    kind = str(kind_text).strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    if isinstance(amount_text, bool):
        raise ValueError("Số tiền phải là số nguyên dương")

    try:
        amount = int(str(amount_text).strip())
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    if kind == "CHI":
        current_bal = balance(book)
        if amount > current_bal:
            raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(current_bal)}")

    new_tx = [next_code(book), kind, amount]
    book.append(new_tx)
    return new_tx


def totals(book):
    total_in = 0
    total_out = 0
    for _, kind, amount in book:
        if kind == "THU":
            total_in += amount
        else:
            total_out += amount
    return total_in, total_out, OPENING + total_in - total_out


def top_expenses(book, k):
    if k <= 0:
        return []
    expenses = [tx for tx in book if tx[1] == "CHI"]
    ranked = sorted(expenses, key=lambda tx: tx[2], reverse=True)
    return ranked[:k]


def benchmark(sizes, number=10):
    rows = []
    for n in sizes:
        book = make_big_book(n)
        ms = (timeit.timeit(lambda: balance(book), number=number) / number) * 1000
        byte_size = sys.getsizeof(book)
        rows.append((n, ms, byte_size))
    return rows
