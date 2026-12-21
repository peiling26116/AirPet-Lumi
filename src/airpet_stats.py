from airpet_data import load_csv


def calculate_stats(values):
    """計算平均值、最高值與最低值。"""

    if len(values) == 0:
        return None

    result = {
        "average": round(sum(values) / len(values), 2),
        "maximum": max(values),
        "minimum": min(values)
    }

    return result


def count_moods(data):
    """使用遞迴統計巢狀資料中的心情次數。"""

    counts = {
        "Happy": 0,
        "Tired": 0,
        "Wet": 0,
        "Angry": 0
    }

    # 基底條件：遇到單一心情文字
    if isinstance(data, str):

        if data in counts:
            counts[data] = 1

        return counts

    # 遞迴處理串列
    elif isinstance(data, list):

        for item in data:

            result = count_moods(item)

            for mood in counts:
                counts[mood] += result[mood]

    # 遞迴處理字典
    elif isinstance(data, dict):

        for key in data:

            result = count_moods(data[key])

            for mood in counts:
                counts[mood] += result[mood]

    return counts


def group_by_date(records):
    """將歷史紀錄依照日期分組。"""

    daily_records = {}

    for record in records:

        date = record["time"][:10]

        if date not in daily_records:
            daily_records[date] = []

        daily_records[date].append(record)

    return daily_records


def show_daily_stats(records):
    """顯示每日環境數值與心情統計。"""

    daily_records = group_by_date(records)

    for date in daily_records:

        day_data = daily_records[date]

        co2_values = []
        temp_values = []
        hum_values = []

        for record in day_data:

            co2_values.append(record["co2"])
            temp_values.append(record["temperature"])
            hum_values.append(record["humidity"])

        co2_stats = calculate_stats(co2_values)
        temp_stats = calculate_stats(temp_values)
        hum_stats = calculate_stats(hum_values)

        moods = count_moods(day_data)

        print("\n==============================")
        print(f"Date: {date}")
        print(f"Total records: {len(day_data)}")

        print("\nCO2 (ppm)")
        print(f"Average: {co2_stats['average']:.2f}")
        print(f"Maximum: {co2_stats['maximum']}")
        print(f"Minimum: {co2_stats['minimum']}")

        print("\nTemperature (C)")
        print(f"Average: {temp_stats['average']:.2f}")
        print(f"Maximum: {temp_stats['maximum']:.2f}")
        print(f"Minimum: {temp_stats['minimum']:.2f}")

        print("\nHumidity (%)")
        print(f"Average: {hum_stats['average']:.2f}")
        print(f"Maximum: {hum_stats['maximum']:.2f}")
        print(f"Minimum: {hum_stats['minimum']:.2f}")

        print("\nMood statistics")

        for mood in moods:
            print(f"{mood}: {moods[mood]}")

    return daily_records


def main():
    """執行歷史資料統計。"""

    try:

        records = load_csv()

        if len(records) == 0:
            print("No historical data.")

        else:
            show_daily_stats(records)

    except OSError as error:
        print("File error:", error)

    except (ValueError, KeyError, TypeError) as error:
        print("Data error:", error)


if __name__ == "__main__":
    main()