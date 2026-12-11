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