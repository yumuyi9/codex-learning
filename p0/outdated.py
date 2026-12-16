MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def main():
    while True:
        try:
            date = parse_date(input("Date: ").strip())
        except ValueError:
            # 日期格式或数值无效时，回到循环开头重新询问。
            continue
        print(date)
        return


def parse_date(date):
    if "/" in date:
        month, day, year = date.split("/")
    else:
        month_name, day, year = date.split()
        if not day.endswith(","):
            raise ValueError("A comma must follow the day")
        day = day[:-1]
        # 列表索引从 0 起，月份从 1 起，所以需要加 1。
        month = str(MONTHS.index(month_name) + 1)

    if not all(part.isascii() and part.isdigit() for part in (month, day, year)):
        raise ValueError("Date components must be digits")
    month, day, year = int(month), int(day), int(year)

    # 题目只要求日期在 1–31 内，不必检查各个月份的实际天数。
    if not (1 <= month <= 12 and 1 <= day <= 31 and 1 <= year <= 9999):
        raise ValueError("Date out of range")

    # 04d 和 02d 会在数字左侧补零，达到指定的宽度。
    return f"{year:04d}-{month:02d}-{day:02d}"


if __name__ == "__main__":
    main()
