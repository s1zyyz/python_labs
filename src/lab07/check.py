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