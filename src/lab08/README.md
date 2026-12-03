# Лабораторная работа №8

## `src/lab08/models.py`

```python
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    rec = {
        "fio": fio.strip() if isinstance(fio, str) else fio,
        "birthdate": birthdate,
        "group": group.strip() if isinstance(group, str) else group,
        "gpa": float(gpa) if type(gpa) in (int, float) else gpa,
    }
    validate_student(rec)
    return rec


def validate_student(rec):
    if not isinstance(rec, dict) or set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError("Неверный набор ключей записи")

    if not isinstance(rec["fio"], str) or not rec["fio"].strip():
        raise ValueError(f"fio: ожидалась непустая строка, получено {rec['fio']!r}")

    if not isinstance(rec["group"], str) or not rec["group"].strip():
        raise ValueError(f"group: ожидалась непустая строка, получено {rec['group']!r}")

    b = rec["birthdate"]
    if not isinstance(b, str) or len(b) != 10 or b[4] != "-" or b[7] != "-":
        raise ValueError(f"birthdate: ожидался формат YYYY-MM-DD, получено {b!r}")

    try:
        b_date = date.fromisoformat(b)
    except ValueError:
        raise ValueError(f"birthdate: несуществующая дата {b!r}")

    if b_date > date.today():
        raise ValueError(f"birthdate: дата рождения в будущем ({b!r})")

    gpa = rec["gpa"]
    if type(gpa) not in (int, float) or not (0 <= gpa <= 5):
        raise ValueError(f"gpa: ожидалось число от 0 до 5, получено {gpa!r}")


def student_age(rec, today=None):
    validate_student(rec)
    b = date.fromisoformat(rec["birthdate"])
    today = today or date.today()
    age = today.year - b.year
    if (today.month, today.day) < (b.month, b.day):
        age -= 1
    return age


def student_to_dict(rec):
    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": float(rec["gpa"]),
    }


def student_from_dict(d):
    if not isinstance(d, dict) or set(d.keys()) != set(STUDENT_FIELDS):
        raise ValueError("Неверный набор ключей в словаре")
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])


def format_student(rec):
    validate_student(rec)
    parts = rec["fio"].split()
    initials = "".join(p[0].upper() + "." for p in parts[1:])
    short_fio = f"{parts[0]} {initials}".strip()
    age = student_age(rec)
    return f"{short_fio} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"

if __name__ == "__main__":
    s1 = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
    print(format_student(s1))

    s2 = make_student("Сидоров Алексей Дмитриевич", "2007-09-20", "БИВТ-26-6-1", 3.85)
    print("Возраст 19 сентября:", student_age(s2, today=date(2026, 9, 19)))
    print("Возраст 20 сентября:", student_age(s2, today=date(2026, 9, 20)))

    make_student("Смирнова Мария Павловна", "2007-01-10", "БИВТ-26-6-2", 7)
```

## `src/lab08/serialize.py`

```python
import json
from .models import student_from_dict, student_to_dict


def students_to_json(students, path):
    data = [student_to_dict(s) for s in students]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if not isinstance(raw, list):
        raise ValueError("Ожидался список записей")

    result = []
    for i, item in enumerate(raw, start=1):
        try:
            result.append(student_from_dict(item))
        except ValueError as e:
            raise ValueError(f"Запись №{i}: {e}")
    return result

if __name__ == "__main__":
    from .models import format_student

 
    students = students_from_json("data/lab08/students_input.json")
    for s in students:
        print(format_student(s))
    students_to_json(students, "data/lab08/students_output.json")

```

## Скриншоты работы

![Корректные записи туда-обратно](../../images/lab08/output.png)

![Запись с неверной датой](../../images/lab08/errdate.png)

![Запись с gpa = 7](../../images/lab08/errgpa.png)