import re


def main():
    print(count(input("Text: ")))


def count(s):
    # 两侧的 \b 要求单词边界，因此逗号旁边能匹配，album 里面不能。
    return len(re.findall(r"\bum\b", s, flags=re.IGNORECASE))


if __name__ == "__main__":
    main()
