class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def _check_head(head) -> None:
    """Проверяет, что head — это Node или None (пустой список).
    Неверный тип head — TypeError."""
    if head is not None and type(head) != Node:
        raise TypeError("head must be Node or None")

def ll_from_list(values: list):
    """Собирает односвязный список из обычного list и возвращает голову.
    Неверный тип values — TypeError.

    ll_from_list([]) -> None
    ll_from_list([1, 2, 3]) -> [1] -> [2] -> [3] -> None
    """
    if type(values) != list:
        raise TypeError("values must be list")
    head = None
    tail = None
    for x in values:
        node = Node(x)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head

def ll_to_list(head) -> list:
    """Значения узлов от головы к хвосту. Неверный тип head — TypeError.

    ll_to_list(ll_from_list([1, 2, 3])) -> [1, 2, 3]
    ll_to_list(None) -> []
    """
    _check_head(head)
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result

def ll_length(head) -> int:
    """Количество узлов в списке, проходом от головы. Неверный тип head — TypeError.

    ll_length(None) -> 0
    ll_length(ll_from_list([1, 2, 3])) -> 3
    """
    _check_head(head)
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count

def ll_prepend(head, value):
    """Новый узел со значением value в начале списка. Возвращает новую голову, O(1).
    Неверный тип head — TypeError.

    head = ll_prepend(None, 1) -> [1] -> None
    head = ll_prepend(head, 0) -> [0] -> [1] -> None
    """
    _check_head(head)
    return Node(value, head)

def ll_append(head, value):
    """Добавляет value в конец списка. Возвращает голову (для пустого — новый узел),
    проход до хвоста — O(n). Неверный тип head — TypeError.

    head = ll_append(ll_from_list([1, 2]), 3) -> [1] -> [2] -> [3] -> None
    """
    _check_head(head)
    node = Node(value)
    if head is None:
        return node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = node
    return head

def ll_insert(head, idx: int, value):
    """Вставляет value по индексу idx, длина списка увеличивается на 1.
    idx == 0 — вставка в начало, idx == ll_length(head) — в конец.
    Индекс вне диапазона [0, len] — IndexError, неверный тип idx — TypeError.
    Неверный тип head — TypeError.

    ll_repr(ll_insert(ll_from_list([1, 3]), 1, 2)) -> "[1] -> [2] -> [3] -> None"
    """
    _check_head(head)
    if type(idx) != int:
        raise TypeError("idx must be int")
    if idx < 0:
        raise IndexError("insert index out of range")
    if idx == 0:
        return ll_prepend(head, value)
    prev = head
    i = 1
    while prev is not None and i < idx:
        prev = prev.next
        i += 1
    if prev is None:
        raise IndexError("insert index out of range")
    prev.next = Node(value, prev.next)
    return head

def ll_remove(head, value):
    """Удаляет первое вхождение value. Возвращает голову (None, если список опустел).
    Если value нет в списке — ValueError (как у list.remove).
    Неверный тип head — TypeError.

    ll_repr(ll_remove(ll_from_list([1, 2, 1]), 1)) -> "[2] -> [1] -> None"
    """
    _check_head(head)
    prev = None
    cur = head
    while cur is not None:
        if cur.value == value:
            if prev is None:
                return cur.next
            prev.next = cur.next
            return head
        prev = cur
        cur = cur.next
    raise ValueError(f"{value!r} not in list")

def ll_remove_at(head, idx: int):
    """Удаляет узел по индексу idx. Возвращает голову (None, если список опустел).
    Некорректный индекс — IndexError, неверный тип idx — TypeError.
    Неверный тип head — TypeError.

    ll_repr(ll_remove_at(ll_from_list([1, 2, 3]), 1)) -> "[1] -> [3] -> None"
    """
    _check_head(head)
    if type(idx) != int:
        raise TypeError("idx must be int")
    if idx < 0:
        raise IndexError("remove index out of range")
    prev = None
    cur = head
    i = 0
    while cur is not None and i < idx:
        prev = cur
        cur = cur.next
        i += 1
    if cur is None:
        raise IndexError("remove index out of range")
    if prev is None:
        return cur.next
    prev.next = cur.next
    return head

def ll_reverse(head):
    """Разворачивает список на месте, итеративно, тремя ссылками prev / cur / nxt.
    Новые узлы не создаются, значения не копируются. Возвращает новую голову.
    Неверный тип head — TypeError.

    ll_repr(ll_reverse(ll_from_list([1, 2, 3]))) -> "[3] -> [2] -> [1] -> None"
    """
    _check_head(head)
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

def ll_repr(head) -> str:
    """Строковое представление списка. Пустой список — "None".
    Неверный тип head — TypeError.

    ll_repr(ll_from_list([1, 2, 3])) -> "[1] -> [2] -> [3] -> None"
    ll_repr(None) -> "None"
    """
    _check_head(head)
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    if len(parts) == 0:
        return "None"
    return " -> ".join(parts) + " -> None"

if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    print(f"Список: {ll_repr(head)}, длина: {ll_length(head)}")

    head = ll_prepend(head, 0)
    head = ll_append(head, 4)
    head = ll_insert(head, 2, 99)
    print(f"После prepend/append/insert: {ll_repr(head)}")
    print(f"ll_to_list: {ll_to_list(head)}")

    print(f"До reverse:    {ll_repr(head)}")
    head = ll_reverse(head)
    print(f"После reverse: {ll_repr(head)}")

    head = ll_remove(head, 99)
    head = ll_remove_at(head, 0)
    print(f"После remove/remove_at: {ll_repr(head)}")
