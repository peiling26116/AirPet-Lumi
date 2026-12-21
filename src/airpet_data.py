import csv
from datetime import datetime
from pathlib import Path

# ----- CSV 儲存設定 -----
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CSV_FILE = DATA_DIR / "airpet_history.csv"


def save_csv(co2, temp, hum, mood):
    """將感測資料儲存至 CSV 檔案。"""

    # 自動建立資料夾
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # 判斷是否需要建立標題
    new_file = not CSV_FILE.exists() or CSV_FILE.stat().st_size == 0

    # 取得目前時間
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 以追加模式開啟 CSV
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # 第一次建立檔案時寫入標題
        if new_file:
            writer.writerow([
                "time",
                "co2",
                "temperature",
                "humidity",
                "mood"
            ])

        # 寫入感測資料
        writer.writerow([
            now,
            co2,
            temp,
            hum,
            mood
        ])

    print("CSV saved!")


def load_csv():
    """讀取 CSV 歷史資料並回傳串列。"""

    records = []

    with open(CSV_FILE, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            record = {
                "time": row["time"],
                "co2": int(row["co2"]),
                "temperature": float(row["temperature"]),
                "humidity": float(row["humidity"]),
                "mood": row["mood"]
            }

            records.append(record)

    return records