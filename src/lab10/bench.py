import timeit
from collections import deque
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend

SIZES = (10000, 100000)
HEADER = ("operation", "n", "list", "deque/ll", "times")

def bench_queue() -> list:
    """n раз list.pop(0) против n раз deque.popleft()."""
    rows = []
    for n in SIZES:
        lst = list(range(n))
        dq = deque(range(n))
        t_list = timeit.timeit(lambda: lst.pop(0), number=n)
        t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
        rows.append(("queue", n, f"{t_list:.6f}", f"{t_deque:.6f}", f"{t_list / t_deque:.1f}x"))
    return rows

def bench_prepend() -> list:
    """n раз list.insert(0, 0) против n раз head = ll_prepend(head, 0)."""
    rows = []
    for n in SIZES:
        lst = []
        head = None

        def prepend_step():
            nonlocal head
            head = ll_prepend(head, 0)

        t_list = timeit.timeit(lambda: lst.insert(0, 0), number=n)
        t_ll = timeit.timeit(prepend_step, number=n)
        rows.append(("prepend", n, f"{t_list:.6f}", f"{t_ll:.6f}", f"{t_list / t_ll:.1f}x"))
    return rows

def pretty_print(rows: list[str], header: tuple[str]) -> None:
    rows_with_header = [header] + rows
    col_widths = [max(len(str(row[i])) for row in rows_with_header) for i in range(len(header))]
    header_line = " | ".join(f"{str(header[i]):<{col_widths[i]}}" for i in range(len(header)))
    print(header_line)
    print("-" * len(header_line))
    for row in rows:
        formatted_cells = []
        for i in range(len(row)):
            formatted_cells.append(f"{str(row[i]):<{col_widths[i]}}")
        print(" | ".join(formatted_cells))

if __name__ == "__main__":
    rows = []
    rows.extend(bench_queue())
    rows.extend(bench_prepend())
    pretty_print(rows, HEADER)
    Path("data/lab10").mkdir(parents=True, exist_ok=True)
    write_csv(rows, "data/lab10/bench.csv", HEADER)
