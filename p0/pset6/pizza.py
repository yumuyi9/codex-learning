import csv
import sys

from tabulate import tabulate


def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]
    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        # 让 csv 模块处理换行和字段里的引号、逗号。
        with open(filename, encoding="utf-8-sig", newline="") as menu:
            rows = list(csv.reader(menu))
    except FileNotFoundError:
        sys.exit("File does not exist")

    # 第一行提供列名，grid 给每一行加上表格边框。
    print(tabulate(rows, headers="firstrow", tablefmt="grid"))


if __name__ == "__main__":
    main()
