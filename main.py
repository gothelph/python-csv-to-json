"""Преобразовать таблицу CSV в массив JSON."""

import argparse
import csv
import json
from pathlib import Path


def convert(path: Path, delimiter: str) -> str:
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, delimiter=delimiter, strict=True)
        fields = reader.fieldnames
        if not fields or any(not field.strip() for field in fields):
            raise ValueError("CSV должен начинаться со строки с именами полей.")
        if len(set(fields)) != len(fields):
            raise ValueError("Имена полей должны быть уникальными.")

        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Строка {reader.line_num}: число столбцов не совпадает с заголовком.")
            rows.append(row)
    return json.dumps(rows, ensure_ascii=False, indent=2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Конвертер CSV в JSON")
    parser.add_argument("file", type=Path, metavar="CSV")
    parser.add_argument("--delimiter", choices=("comma", "semicolon"), default="comma")
    parser.add_argument("--output", type=Path, metavar="JSON", help="путь к новому файлу")
    args = parser.parse_args()

    try:
        delimiter = "," if args.delimiter == "comma" else ";"
        result = convert(args.file, delimiter)
        if args.output is None:
            print(result)
        else:
            with args.output.open("x", encoding="utf-8") as file:
                file.write(result + "\n")
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"Не удалось преобразовать CSV: {exc}\n")


if __name__ == "__main__":
    main()
