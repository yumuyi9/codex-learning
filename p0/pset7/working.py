import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    # 起止时间使用同一种格式，且各自都允许省略分钟。
    time_pattern = r"([1-9]|1[0-2])(?::([0-5][0-9]))? (AM|PM)"
    match = re.fullmatch(time_pattern + " to " + time_pattern, s)
    if match is None:
        raise ValueError("Invalid time range")

    start_hour, start_minute, start_period, end_hour, end_minute, end_period = match.groups()
    start = format_time(start_hour, start_minute, start_period)
    end = format_time(end_hour, end_minute, end_period)
    return f"{start} to {end}"


def format_time(hour, minute, period):
    # 取模把 12 AM 变成 0，PM 再加 12，刚好也涵盖正午。
    hour_24 = int(hour) % 12
    if period == "PM":
        hour_24 += 12
    return f"{hour_24:02d}:{minute or '00'}"


if __name__ == "__main__":
    main()
