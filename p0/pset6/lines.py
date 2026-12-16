import sys


def main():
    # sys.argv[0] 是脚本名，用户需要再提供一个文件名。
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]
    if not filename.endswith(".py"):
        sys.exit("Not a Python file")

    count = 0
    try:
        with open(filename, encoding="utf-8-sig") as source:
            for line in source:
                text = line.strip()
                # 空行或整行注释不计数。代码后的行尾注释不影响计数。
                if text and not text.startswith("#"):
                    count += 1
    except FileNotFoundError:
        sys.exit("File does not exist")

    print(count)


if __name__ == "__main__":
    main()
