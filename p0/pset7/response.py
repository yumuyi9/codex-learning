from validator_collection import checkers


def main():
    email = input("What's your email address? ")
    # 只校验地址格式，不检查 DNS 或尝试投递邮件。
    print("Valid" if checkers.is_email(email, check_exists=False) else "Invalid")


if __name__ == "__main__":
    main()
