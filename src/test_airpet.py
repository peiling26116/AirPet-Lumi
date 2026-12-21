from airpet_stats import calculate_stats
from airpet_stats import count_moods
from airpet_stats import group_by_date


def test_calculate_stats():
    """測試環境數值統計。"""

    values = [800, 1000, 1200]

    result = calculate_stats(values)

    assert result["average"] == 1000
    assert result["maximum"] == 1200
    assert result["minimum"] == 800

    print("PASS: calculate_stats")


def test_empty_data():
    """測試空資料。"""

    assert calculate_stats([]) is None

    print("PASS: empty data")


def test_count_moods():
    """測試遞迴心情統計。"""

    data = [
        {"mood": "Happy"},
        {"mood": "Tired"},
        [
            {"mood": "Angry"},
            {"mood": "Angry"},
            {"mood": "Wet"}
        ]
    ]

    result = count_moods(data)

    assert result["Happy"] == 1
    assert result["Tired"] == 1
    assert result["Wet"] == 1
    assert result["Angry"] == 2

    print("PASS: count_moods")


def test_empty_moods():
    """測試沒有心情紀錄的情況。"""

    result = count_moods([])

    assert result["Happy"] == 0
    assert result["Tired"] == 0
    assert result["Wet"] == 0
    assert result["Angry"] == 0

    print("PASS: empty moods")


def test_group_by_date():
    """測試歷史資料日期分組。"""

    records = [
        {"time": "2026-12-21 10:00:00"},
        {"time": "2026-12-21 10:00:10"},
        {"time": "2026-12-22 10:00:00"}
    ]

    result = group_by_date(records)

    assert len(result) == 2
    assert len(result["2026-12-21"]) == 2
    assert len(result["2026-12-22"]) == 1

    print("PASS: group_by_date")


def main():
    """執行所有自動化測試。"""

    test_calculate_stats()
    test_empty_data()
    test_count_moods()
    test_empty_moods()
    test_group_by_date()

    print("--------------------")
    print("All tests passed!")


if __name__ == "__main__":
    main()