import csv
import random
import timeit
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort

HEADER = ("task", "n", "impl", "seconds")


def bench_sorts(n):
    """Четыре сортировки на одном случайном списке."""
    nums = [random.randrange(-n, n) for _ in range(n)]
    rows = []

    seconds = timeit.timeit(lambda: sorted(nums), number=10) / 10
    rows.append(("sort", n, "sorted", seconds))

    for fn in (bubble_sort, insertion_sort, selection_sort):
        if n >= 100_000:
            rows.append(("sort", n, fn.__name__, "> 60"))
        else:
            seconds = timeit.timeit(lambda: fn(nums), number=1)
            rows.append(("sort", n, fn.__name__, seconds))
    return rows


def bench_search():
    """Одни и те же 10 000 запросов к списку из 100 000."""
    n = 100_000
    nums = [random.randrange(2 * n) for _ in range(n)]
    queries = [random.randrange(2 * n) for _ in range(10_000)]

    sort_seconds = timeit.timeit(lambda: sorted(nums), number=10) / 10
    sorted_nums = sorted(nums)

    def run_queries(fn, data):
        for x in queries:
            fn(data, x)

    linear_seconds = timeit.timeit(lambda: run_queries(linear_search, nums), number=1)
    binary_seconds = timeit.timeit(
        lambda: run_queries(binary_search, sorted_nums), number=10
    ) / 10

    return [
        ("search", n, "sorted", sort_seconds),
        ("search", n, "linear_search", linear_seconds),
        ("search", n, "binary_search", binary_seconds),
    ]


def bench_two_sum(n):
    """Two Sum: нужная пара — в самом конце списка, чтобы brute был честно O(n^2)."""
    nums = [random.randint(-n, n) for _ in range(n - 2)]
    nums.extend((n + 1, n + 2))
    target = 2 * n + 3

    brute_seconds = timeit.timeit(lambda: two_sum_brute(nums, target), number=1)
    fast_seconds = timeit.timeit(lambda: two_sum_fast(nums, target), number=10) / 10

    return [
        ("two_sum", n, "two_sum_brute", brute_seconds),
        ("two_sum", n, "two_sum_fast", fast_seconds),
    ]


def main():
    random.seed(42)
    rows = []
    for n in (1_000, 10_000, 100_000):
        rows.extend(bench_sorts(n))
    rows.extend(bench_search())
    for n in (1_000, 10_000):
        rows.extend(bench_two_sum(n))

    
    print(f"{'task':<8} {'n':>7}  {'impl':<15} {'seconds':>10}")
    for task, n, impl, seconds in rows:
        value = f"{seconds:.6f}" if isinstance(seconds, float) else seconds
        print(f"{task:<8} {n:>7}  {impl:<15} {value:>10}")

   
    write_csv(rows, Path("data/lab07/bench.csv"), header=HEADER)
    


if __name__ == "__main__":
    main()