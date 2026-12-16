# Лабораторная работа №8

## `src/lab09/group.py`
```python
import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student


def ensure_storage(path):
    path = Path(path)
    if not path.exists():
        save_students(path, [])


def load_students(path):
    ensure_storage(path)
    students = []

    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError("Ожидался заголовок fio,birthdate,group,gpa")

        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Строка {reader.line_num}: ожидалось четыре поля")

            try:
                row["gpa"] = float(row["gpa"])
                student = student_from_dict(row)
            except ValueError as error:
                raise ValueError(f"Строка {reader.line_num}: {error}") from error

            students.append(student)

    return students


def save_students(path, students):
    for student in students:
        validate_student(student)

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student):
    validate_student(student)
    students = load_students(path)
    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None):
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("Сортировка возможна по fio или gpa")

    students = load_students(path)
    if sort_by is None:
        return students

    return sorted(students, key=lambda student: student[sort_by])


def find_students(path, substr):
    query = substr.casefold()
    found = []

    for student in load_students(path):
        if query in student["fio"].casefold():
            found.append(student)

    return found


def remove_student(path, fio):
    students = load_students(path)
    remaining = []

    for student in students:
        if student["fio"] != fio:
            remaining.append(student)

    removed = len(students) - len(remaining)
    if removed > 0:
        save_students(path, remaining)

    return removed


def update_student(path, fio, **fields):
    for name in fields:
        if name not in STUDENT_FIELDS:
            raise KeyError(name)

    students = load_students(path)

    for index, student in enumerate(students):
        if student["fio"] == fio:
            students[index] = {**student, **fields}
            save_students(path, students)
            return True

    return False
```

## `src/lab09/cli_students.py`
``` python
import argparse
import sys

from src.lab08.models import format_student, make_student
from .group import (
    add_student,
    find_students,
    list_students,
    remove_student,
    update_student,
)


def parse_args():
    parser = argparse.ArgumentParser(description="CSV-база студентов")
    parser.add_argument("--db", default="data/lab09/students.csv")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add")
    add.add_argument("--fio", required=True)
    add.add_argument("--birthdate", required=True)
    add.add_argument("--group", required=True)
    add.add_argument("--gpa", required=True)

    listing = commands.add_parser("list")
    listing.add_argument("--sort", choices=("fio", "gpa"))

    find = commands.add_parser("find")
    find.add_argument("--q", required=True)

    remove = commands.add_parser("remove")
    remove.add_argument("--fio", required=True)

    update = commands.add_parser("update")
    update.add_argument("--fio", required=True)
    update.add_argument("--birthdate")
    update.add_argument("--group")
    update.add_argument("--gpa")

    return parser.parse_args()


def parse_gpa(value):
    try:
        return float(value)
    except ValueError:
        raise ValueError(f"gpa: ожидалось число, получено {value!r}")


def main():
    args = parse_args()

    try:
        if args.command == "add":
            gpa = parse_gpa(args.gpa)
            student = make_student(args.fio, args.birthdate, args.group, gpa)
            add_student(args.db, student)
            print("Студент добавлен")

        elif args.command == "list":
            for student in list_students(args.db, args.sort):
                print(format_student(student))

        elif args.command == "find":
            for student in find_students(args.db, args.q):
                print(format_student(student))

        elif args.command == "remove":
            removed = remove_student(args.db, args.fio)
            print("Удалено записей:", removed)

        elif args.command == "update":
            fields = {}

            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if args.group is not None:
                fields["group"] = args.group
            if args.gpa is not None:
                fields["gpa"] = parse_gpa(args.gpa)

            if update_student(args.db, args.fio, **fields):
                print("Запись обновлена")
            else:
                print("Студент не найден")

    except (ValueError, KeyError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
```



### Добавление студента
![Добавление студента](../../images/lab09/addst.png)

### Список без сортировки
![Список без сортировки](../../images/lab09/listwos.png)

### Список с сортировкой по GPA
![Список с сортировкой по GPA](../../images/lab09/listsort.png)

### Обновление GPA
![Обновление GPA](../../images/lab09/upgpa.png)

### Удаление студента
![Удаление студента](../../images/lab09/del.png)