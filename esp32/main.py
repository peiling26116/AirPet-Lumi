import network
import time
import json
from machine import Pin, I2C
from umqtt.simple import MQTTClient

# ----- Wi-Fi 設定 -----
STUDENT_ID = "D1546599"
WIFI_SSID = "Peil_"
WIFI_PASS = "20061106"

# ----- MQTT 設定 -----
MQTT_BROKER = "172.20.10.7"
MQTT_PORT = 1883
MQTT_USER = "airpet"
MQTT_PASS = "penny951106"

CLIENT_ID = (STUDENT_ID + "_esp32").encode()

TOPIC = (
    STUDENT_ID + "/aita/esp32/airpet"
).encode()

CONTROL_TOPIC = (
    STUDENT_ID + "/aita/esp32/airpet/control"
).encode()

STATUS_TOPIC = (
    STUDENT_ID + "/aita/esp32/airpet/status"
).encode()

# ----- 感測器設定 -----
i2c = I2C(
    0,
    scl=Pin(22),
    sda=Pin(21),
    freq=100000
)

ADDRESS = 0x62
INTERVAL = 10

# ----- RGB 腳位設定 -----
red = Pin(25, Pin.OUT)
green = Pin(26, Pin.OUT)
blue = Pin(27, Pin.OUT)

# ----- 心情顏色 -----
COLORS = {
    "Angry": [1, 0, 0],
    "Tired": [1, 1, 0],
    "Wet": [0, 0, 1],
    "Happy": [0, 1, 0]
}

# ----- 寵物狀態 -----
awake = True
pending_command = ""
client = None


def wifi_connect():
    """連接 Wi-Fi。"""

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    if not wlan.isconnected():
        wlan.connect(WIFI_SSID, WIFI_PASS)

        for i in range(20):
            if wlan.isconnected():
                break

            print("Connecting WiFi...")
            time.sleep(1)

    if not wlan.isconnected():
        raise RuntimeError("WiFi connection failed")

    print("WiFi connected!")
    print("WiFi IP:", wlan.ifconfig()[0])


def mqtt_connect():
    """連接自建 MQTT Broker。"""

    mqtt_client = MQTTClient(
        CLIENT_ID,
        MQTT_BROKER,
        port=MQTT_PORT,
        user=MQTT_USER,
        password=MQTT_PASS,
        keepalive=60
    )

    mqtt_client.set_callback(on_message)
    mqtt_client.connect()
    mqtt_client.subscribe(CONTROL_TOPIC)

    print("MQTT connected!")
    print("Broker:", MQTT_BROKER)
    print("Subscribed:", CONTROL_TOPIC)

    return mqtt_client


def start_sensor():
    """啟動 CO2 感測器。"""

    i2c.writeto(ADDRESS, b'\x21\xb1')
    print("Sensor started")
    time.sleep(5)


def stop_sensor():
    """停止 CO2 感測器。"""

    i2c.writeto(ADDRESS, b'\x3f\x86')
    time.sleep_ms(500)
    print("Sensor stopped")


def read_sensor():
    """讀取 CO2、溫度與濕度。"""

    i2c.writeto(ADDRESS, b'\xec\x05')
    time.sleep_ms(10)

    data = i2c.readfrom(ADDRESS, 9)

    co2 = data[0] * 256 + data[1]

    temp_raw = data[3] * 256 + data[4]
    temperature = -45 + 175 * temp_raw / 65535

    hum_raw = data[6] * 256 + data[7]
    humidity = 100 * hum_raw / 65535

    return co2, temperature, humidity


def get_mood(co2, humidity):
    """依照環境數值判斷寵物心情。"""

    if co2 >= 1500:
        return "Angry"

    elif co2 >= 1000:
        return "Tired"

    elif humidity >= 75:
        return "Wet"

    else:
        return "Happy"


def set_rgb(mood):
    """依照心情設定 RGB 顏色。"""

    color = COLORS[mood]

    red.value(color[0])
    green.value(color[1])
    blue.value(color[2])

    return color


def turn_off_rgb():
    """關閉所有 RGB 燈光。"""

    red.value(0)
    green.value(0)
    blue.value(0)


def create_data(co2, temperature, humidity, mood):
    """建立環境監測資料字典。"""

    data = {
        "device": "AirPet",
        "co2": co2,
        "temperature": round(temperature, 2),
        "humidity": round(humidity, 2),
        "mood": mood
    }

    return data


def publish_status(mode, message):
    """發布寵物目前的運作狀態。"""

    data = {
        "device": "AirPet",
        "mode": mode,
        "message": message
    }

    payload = json.dumps(data)

    client.publish(STATUS_TOPIC, payload.encode())

    print("Status:", payload)


def on_message(topic, msg):
    """接收 MQTT 控制指令。"""

    global pending_command

    command = msg.decode().strip().lower()

    print("Received topic:", topic.decode())
    print("Received message:", command)

    pending_command = command


def handle_command(command):
    """執行睡覺或起床指令。"""

    global awake

    if command == "sleep" or command == "睡覺":

        if awake:
            stop_sensor()
            turn_off_rgb()
            awake = False

        publish_status(
            "sleep",
            "AirPet is sleeping"
        )

    elif command == "wake" or command == "起床":

        if not awake:
            start_sensor()
            awake = True

        publish_status(
            "awake",
            "AirPet is awake"
        )

    else:
        print("Unknown command:", command)


def main():
    """AirPet 主程式。"""

    global client
    global pending_command
    global awake

    turn_off_rgb()

    wifi_connect()

    client = mqtt_connect()

    # 避免感測器仍處於上一次的測量狀態
    try:
        stop_sensor()

    except OSError:
        pass

    start_sensor()
    awake = True

    publish_status(
        "awake",
        "AirPet is awake"
    )

    last_publish = time.ticks_add(
        time.ticks_ms(),
        -INTERVAL * 1000
    )

    last_ping = time.ticks_ms()

    while True:

        try:

            # 檢查是否收到 MQTT 指令
            client.check_msg()

            # 執行收到的控制指令
            if pending_command != "":

                command = pending_command
                pending_command = ""

                handle_command(command)

            now = time.ticks_ms()

            # 每 30 秒維持 MQTT 連線
            if time.ticks_diff(now, last_ping) >= 30000:

                client.ping()
                last_ping = now

            # 起床模式才進行環境監測
            if awake:

                if time.ticks_diff(
                    now,
                    last_publish
                ) >= INTERVAL * 1000:

                    try:
                        co2, temperature, humidity = read_sensor()

                        mood = get_mood(co2, humidity)

                        set_rgb(mood)

                        data = create_data(
                            co2,
                            temperature,
                            humidity,
                            mood
                        )

                        payload = json.dumps(data)

                        client.publish(
                            TOPIC,
                            payload.encode()
                        )

                        print("--------------------")
                        print("CO2:", co2, "ppm")
                        print("Temperature:", temperature, "C")
                        print("Humidity:", humidity, "%")
                        print("Mood:", mood)
                        print("Published:", payload)

                    except OSError as error:

                        turn_off_rgb()
                        print("Sensor or publish error:", error)

                    last_publish = time.ticks_ms()

            time.sleep_ms(200)

        except OSError as error:

            turn_off_rgb()
            print("MQTT connection error:", error)
            print("Please check broker and WiFi")
            break


if __name__ == "__main__":
    main()