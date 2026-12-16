## ЛР10 — Структуры данных: стек, очередь, связный список и бенчмарки

### Теория

Стек (LIFO) хранит элементы в `list`: вершина — последний элемент, `append` и `pop` с конца работают за O(1). Очередь (FIFO) на `list` требовала бы `pop(0)` со сдвигом всех элементов (O(n)), поэтому используется `collections.deque`, где `append` и `popleft` стоят O(1).

Связный список — узлы `Node(value, next)`, связанные ссылками; голова — ссылка на первый узел (`None` для пустого списка). Вставка в начало — O(1), в конец и доступ по индексу — O(n). Функции, которые могут сменить голову, возвращают новую голову: `head = ll_prepend(head, x)`.

Сложности операций:
- стек: `stack_push`, `stack_pop`, `stack_peek` — O(1);
- очередь: `queue_enqueue`, `queue_dequeue`, `queue_peek` — O(1);
- связный список: `ll_prepend` — O(1), `ll_append` — O(n), `ll_insert` и `ll_remove_at` — O(n), `ll_reverse` — O(n).

### Задание 1

Код lab10/structures.py:
```python
from collections import deque

OPENERS = ("(", "[", "{")
PAIRS = {")": "(", "]": "[", "}": "{"}

def stack_push(st: list, item) -> None:
    """Кладёт item на вершину стека (в конец списка).
    Неверный тип st — TypeError.

    st = []; stack_push(st, 1); stack_push(st, 2) -> st == [1, 2]
    """
    if type(st) != list:
        raise TypeError("st must be list")
    st.append(item)

def stack_pop(st: list):
    """Снимает верхний элемент стека и возвращает его.
    Пустой стек — IndexError. Неверный тип st — TypeError.

    stack_pop([1, 2]) -> 2
    """
    if type(st) != list:
        raise TypeError("st must be list")
    if len(st) == 0:
        raise IndexError("pop from empty stack")
    return st.pop()

def stack_peek(st: list):
    """Вершина стека без удаления. Пустой стек — None.
    Неверный тип st — TypeError.

    stack_peek([1, 2]) -> 2
    stack_peek([]) -> None
    """
    if type(st) != list:
        raise TypeError("st must be list")
    if len(st) == 0:
        return None
    return st[-1]

def stack_is_empty(st: list) -> bool:
    """True, если стек пуст, иначе False. Неверный тип st — TypeError.

    stack_is_empty([]) -> True
    stack_is_empty([1]) -> False
    """
    if type(st) != list:
        raise TypeError("st must be list")
    return len(st) == 0

def queue_enqueue(q: deque, item) -> None:
    """Добавляет item в конец очереди (правый край deque).
    Неверный тип q — TypeError.

    q = deque(); queue_enqueue(q, 1); queue_enqueue(q, 2) -> q == deque([1, 2])
    """
    if type(q) != deque:
        raise TypeError("q must be deque")
    q.append(item)

def queue_dequeue(q: deque):
    """Берёт элемент из начала очереди (левый край deque) и возвращает его.
    Пустая очередь — IndexError. Неверный тип q — TypeError.

    queue_dequeue(deque([1, 2])) -> 1
    """
    if type(q) != deque:
        raise TypeError("q must be deque")
    if len(q) == 0:
        raise IndexError("dequeue from empty queue")
    return q.popleft()

def queue_peek(q: deque):
    """Первый элемент очереди без удаления. Пустая очередь — None.
    Неверный тип q — TypeError.

    queue_peek(deque([1, 2])) -> 1
    queue_peek(deque()) -> None
    """
    if type(q) != deque:
        raise TypeError("q must be deque")
    if len(q) == 0:
        return None
    return q[0]

def queue_is_empty(q: deque) -> bool:
    """True, если очередь пуста, иначе False. Неверный тип q — TypeError.

    queue_is_empty(deque()) -> True
    queue_is_empty(deque([1])) -> False
    """
    if type(q) != deque:
        raise TypeError("q must be deque")
    return len(q) == 0

def is_balanced(s: str) -> bool:
    """Проверяет правильность скобочной последовательности для (), [], {}.
    Остальные символы игнорируются. Решение — один проход со стеком.
    Неверный тип s — TypeError.

    is_balanced("([]{})") -> True
    is_balanced("([)]") -> False
    is_balanced("((") -> False
    is_balanced("") -> True
    """
    if type(s) != str:
        raise TypeError("s must be str")
    st = []
    for ch in s:
        if ch in OPENERS:
            stack_push(st, ch)
        elif ch in PAIRS:
            if stack_is_empty(st) or stack_peek(st) != PAIRS[ch]:
                return False
            stack_pop(st)
    return stack_is_empty(st)

if __name__ == "__main__":
    st = []
    stack_push(st, "a")
    stack_push(st, "b")
    print(f"Стек: {st}, вершина: {stack_peek(st)}, пуст: {stack_is_empty(st)}")
    print(f"pop: {stack_pop(st)}, pop: {stack_pop(st)}, пуст: {stack_is_empty(st)}")

    q = deque()
    queue_enqueue(q, 1)
    queue_enqueue(q, 2)
    print(f"Очередь: {list(q)}, первый: {queue_peek(q)}, пуста: {queue_is_empty(q)}")
    print(f"dequeue: {queue_dequeue(q)}, dequeue: {queue_dequeue(q)}, пуста: {queue_is_empty(q)}")

    for s in ("([]{})", "([)]", "((", ""):
        print(f"is_balanced({s!r}) = {is_balanced(s)}")
```

`stack_pop` и `queue_dequeue` на пустой структуре бросают `IndexError`, `stack_peek` и `queue_peek` возвращают `None`. `is_balanced` делает один проход по строке со стеком.

Запуск:
![](../../images/lab10/structures.png)

### Задание 2

Код lab10/linked_list.py:
```python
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
```

`ll_remove` удаляет первое вхождение значения (`ValueError`, если значения нет), `ll_remove_at` — по индексу (`IndexError` при некорректном индексе). `ll_reverse` разворачивает список на месте, меняя ссылки `next`, без создания новых узлов.

Запуск:
![](../../images/lab10/linked_list.png)

`ll_repr` до и после `ll_reverse`:
![](../../images/lab10/reverse.png)

### Задание 3

Код lab10/bench.py:
```python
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
```

Запуск:
![](../../images/lab10/bench.png)

Результаты также сохраняются в `data/lab10/bench.csv` через `write_csv` из ЛР4.

### Выводы по бенчмаркам

`list.pop(0)` удаляет первый элемент сдвигом всех оставшихся — O(n) на операцию и O(n²) на n операций; `deque.popleft()` отвязывает левый блок без сдвига — O(1) и O(n) суммарно. Поэтому при росте n с 10 000 до 100 000 время `list.pop(0)` выросло в 79 раз (0.0276 → 2.172 с), а `popleft()` — примерно в 10.6 раза (0.0011 → 0.0113 с); преимущество deque выросло с 25.9x до 193x.

`list.insert(0, x)` тоже сдвигает весь массив (O(n) на операцию, O(n²) суммарно), а `ll_prepend` создаёт узел и переставляет одну ссылку — O(1) на операцию и O(n) суммарно. Время `ll_prepend` выросло с 0.0041 до 0.0206 с (≈5x при росте n в 10x), а `list.insert(0, x)` — в 54 раза (0.0466 → 2.537 с); преимущество выросло с 11.3x до 122.9x. При этом у связного списка доступ по индексу O(n) и больше расход памяти, поэтому структуру выбирают под задачу.
