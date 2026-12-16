import re


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    # fullmatch 要求整行符合格式，\. 只匹配真正的句点。
    if not re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]{1,3}){3}", ip):
        return False

    # 格式正确后，再确认四段的值都没有超过 255。
    return all(int(part) <= 255 for part in ip.split("."))


if __name__ == "__main__":
    main()
