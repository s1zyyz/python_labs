# ЛР7 — Поиск, сортировка и измерение времени

## Код

### `src/lab07/search.py`
```python
def linear_search(nums, x):
    """
    Индекс первого вхождения x или -1
    """
    for i in range(len(nums)):
        if nums[i] == x:
            return i
    return -1

def binary_search(sorted_nums, x):
    """
    Индекс x в отсортированном по возрастанию списке или -1.
    На неотсортированном списке результат не определён.

    """
    lo, hi = 0, len(sorted_nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_nums[mid] == x:
            return mid
        if sorted_nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def two_sum_brute(nums, target):
    """
    Пара индексов (i, j), i < j, nums[i] + nums[j] == target, или None
    """
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return i, j
    return None

def two_sum_fast(nums, target):

    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return (seen[need], i)
        seen[x] = i
    return None
```
### `src/lab07/sorting.py`
```python
def bubble_sort(nums):
    """
       Новый список, отсортированный по возрастанию. Исходный не меняется
    """
    arr = list(nums)
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def insertion_sort(nums: list[int]) -> list[int]:
    """Сортирует копию списка вставками в отсортированную часть."""
    result = nums.copy()
    for i in range(1, len(result)):
        value = result[i]
        j = i - 1
        while j >= 0 and result[j] > value:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = value
    return result


def selection_sort(nums: list[int]) -> list[int]:
    """Сортирует копию списка, выбирая минимум оставшейся части."""
    result = nums.copy()
    for i in range(len(result) - 1):
        smallest = i
        for j in range(i + 1, len(result)):
            if result[j] < result[smallest]:
                smallest = j
        result[i], result[smallest] = result[smallest], result[i]
    return result
```

### `src/lab07/check.py`
```python
import random
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort
from src.lab07.search import (linear_search, binary_search,
                              two_sum_brute, two_sum_fast)


def check_sorting(fn, trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)
        result = fn(nums)
        expected = sorted(nums)
        assert result == expected, (
            f"{fn.__name__} ошиблась на {nums}: "
            f"получено {result}, ожидалось {expected}"
        )
        assert nums == original, (
            f"{fn.__name__} изменила исходный список: "
            f"было {original}, стало {nums}"
        )


def check_search(trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]

        for _ in range(10):
            x = random.randint(-150, 150)
            try:
                expected = nums.index(x)
            except ValueError:
                expected = -1
            got = linear_search(nums, x)
            assert got == expected, (
                f"linear_search({nums}, {x}) = {got}, ожидалось {expected}"
            )

        sorted_nums = sorted(nums)
        probes = ([random.randint(-150, 150) for _ in range(5)]
                  + sorted_nums[:3] + sorted_nums[-3:])
        for x in probes:
            got = binary_search(sorted_nums, x)
            if x in sorted_nums:
                assert got != -1 and sorted_nums[got] == x, (
                    f"binary_search({sorted_nums}, {x}) = {got} — неверный индекс"
                )
            else:
                assert got == -1, (
                    f"binary_search({sorted_nums}, {x}) = {got}, ожидалось -1"
                )


def check_two_sum(trials=100):
    for _ in range(trials):
        n = random.randint(0, 30)
        nums = [random.randint(-50, 50) for _ in range(n)]
        target = random.randint(-100, 100)
        r1 = two_sum_brute(nums, target)
        r2 = two_sum_fast(nums, target)

        if r1 is None:
            assert r2 is None, (
                f"two_sum_fast нашёл {r2}, а two_sum_brute — None "
                f"на {nums}, target={target}"
            )
        else:
            i, j = r1
            assert i < j and nums[i] + nums[j] == target, (
                f"two_sum_brute вернул неверную пару {r1} "
                f"на {nums}, target={target}"
            )
            assert r2 is not None, (
                f"two_sum_fast вернул None, а two_sum_brute нашёл {r1} "
                f"на {nums}, target={target}"
            )
            i2, j2 = r2
            assert i2 < j2 and nums[i2] + nums[j2] == target, (
                f"two_sum_fast вернул неверную пару {r2} "
                f"на {nums}, target={target}"
            )


if __name__ == "__main__":
    random.seed(42)
    total = 0
    for fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(fn)
        total += 100
        print(f"  {fn.__name__}: OK (100 прогонов)")
    check_search()
    total += 100
    print("  check_search: OK (100 прогонов)")
    check_two_sum()
    total += 100
    print("  check_two_sum: OK (100 прогонов)")
    print(f"OK: {total} проверок")
```

### `src/lab07/bench.py`
```python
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
```
# TEST

**check.py — OK: 500 проверок**

![](../../images/lab07/check.png)

**bench.py — таблица замеров**

![](../../images/lab07/bench.png)

**data/lab07/bench.csv**

![](../../images/lab07/csvb.png)