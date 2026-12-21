import json
from getpass import getpass
import paho.mqtt.client as mqtt

# ----- 匯入自訂模組 -----
from airpet_data import save_csv
from airpet_stats import main as show_stats

# ----- MQTT 設定 -----
STUDENT_ID = "D1546599"

MQTT_BROKER = "127.0.0.1"
MQTT_PORT = 1883
MQTT_USER = "airpet"

CLIENT_ID = STUDENT_ID + "_python"

TOPIC = STUDENT_ID + "/aita/esp32/airpet"


def on_connect(client, userdata, flags, reason_code, properties):
    """連線成功後訂閱 AirPet 資料。"""

    if reason_code == 0:

        print("MQTT connected!")

        client.subscribe(TOPIC)

        print("Subscribed:", TOPIC)

    else:
        print("Connection failed:", reason_code)


def on_message(client, userdata, msg):
    """接收、解析並儲存感測資料。"""

    try:

        # 將 JSON 轉換成字典
        data = json.loads(msg.payload.decode())

        co2 = data["co2"]
        temp = data["temperature"]
        hum = data["humidity"]
        mood = data["mood"]

        # 顯示環境數據
        print("--------------------")
        print(f"CO2: {co2} ppm")
        print(f"Temperature: {temp:.2f} C")
        print(f"Humidity: {hum:.2f} %")
        print(f"Mood: {mood}")

        # 呼叫資料儲存模組
        save_csv(co2, temp, hum, mood)

    except (ValueError, KeyError, TypeError) as error:
        print("Data error:", error)

    except OSError as error:
        print("File error:", error)


def start_receiver():
    """啟動 MQTT 即時監測與資料紀錄。"""

    password = getpass("MQTT password: ")

    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id=CLIENT_ID
    )

    client.username_pw_set(
        MQTT_USER,
        password
    )

    client.on_connect = on_connect
    client.on_message = on_message

    try:

        client.connect(
            MQTT_BROKER,
            MQTT_PORT,
            60
        )

        client.loop_forever()

    except KeyboardInterrupt:
        print("\nAirPet receiver stopped.")

    except OSError as error:
        print("MQTT connection error:", error)

    finally:
        client.disconnect()


def get_choice():
    """取得使用者選擇並驗證輸入。"""

    while True:

        choice = input("Please enter 1, 2 or 3: ").strip()

        if choice in ["1", "2", "3"]:
            return choice

        else:
            print("Invalid input. Please try again.")


def main():
    """AirPet Lumi 主選單。"""

    while True:

        print("\n==============================")
        print("       AirPet Lumi")
        print("==============================")
        print("1. Start monitoring")
        print("2. View daily statistics")
        print("3. Exit")
        print("==============================")

        choice = get_choice()

        if choice == "1":

            start_receiver()

        elif choice == "2":

            show_stats()

        elif choice == "3":

            print("Goodbye, Lumi!")
            break


if __name__ == "__main__":
    main()