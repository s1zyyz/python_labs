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