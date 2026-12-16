import re


def main():
    print(parse(input("HTML: ")))


def parse(s):
    # 只找 iframe 开始标签中的 src。跳过其他属性的引号内容。
    match = re.search(
        r"""<iframe(?=\s)(?:[^<>"']|"[^"]*"|'[^']*')*?"""
        r'\s+src\s*=\s*"https?://(?:www\.)?youtube\.com/embed/([A-Za-z0-9_-]+)"',
        s,
    )
    if match is None:
        return None

    # 第一组括号捕获视频 ID，短链接直接使用这个 ID。
    return "https://youtu.be/" + match.group(1)


if __name__ == "__main__":
    main()
