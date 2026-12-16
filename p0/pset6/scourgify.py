import csv
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_name, output_name = sys.argv[1:]
    cleaned_rows = []
    try:
        with open(input_name, encoding="utf-8-sig", newline="") as source:
            for row in csv.DictReader(source):
                # DictReader 先把带引号的姓名读成一个字段，再拆字段里的逗号。
                last, first = row["name"].split(",", 1)
                cleaned_rows.append({
                    "first": first.strip(),
                    "last": last.strip(),
                    "house": row["house"],
                })
    except (OSError, UnicodeError):
        sys.exit(f"Could not read {input_name}")

    # 输入读完后才打开输出文件，fieldnames 决定表头和列顺序。
    with open(output_name, "w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(cleaned_rows)


if __name__ == "__main__":
    main()
