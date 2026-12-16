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
