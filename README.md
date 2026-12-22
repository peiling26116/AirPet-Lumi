# AirPet Lumi｜會呼吸的電子寵物

> 空氣有情緒，呼吸有溫度。

AirPet Lumi 是一款結合 ESP32、環境感測器、MQTT、Python 與 Node-RED 的智慧電子寵物，透過環境數據改變寵物心情與 RGB 燈光，讓使用者以更直覺、有趣的方式了解室內空氣品質。

## 1. 專題基本資訊

| 項目 | 內容 |
|---|---|
| 專題名稱 | AirPet Lumi |
| 開發者 | 蔣沛凌 Penny |
| 學號 | D1546599 |
| 學程 | AI 技術與應用學士學位學程 |
| 課程 | 基礎程式設計（一） |
| 開發年度 | 2026 |

## 2. 設計動機與使用者情境

大學生經常長時間待在宿舍或室內讀書，容易忽略空氣品質與環境變化。傳統環境監測設備大多以數字呈現資訊，使用者可能因為缺乏直覺感受而忽略這些數據。

因此，本專題將環境監測設備設計成具有心情的電子寵物 Lumi，透過不同表情、燈光及文字提醒，將抽象的環境數值轉換為容易理解的資訊。

### 使用者故事

身為一名經常待在宿舍的大學生，我希望能透過電子寵物的心情了解目前的室內環境，並在二氧化碳濃度升高時收到提醒，讓我養成適時開窗通風的習慣。

## 3. 系統主要功能

- CO₂ 濃度即時監測
- 溫度與濕度即時監測
- 每 10 秒傳送一次環境資料
- 四種寵物心情判斷
- RGB LED 心情燈光
- MQTT 雙向通訊
- 遠端睡眠與起床控制
- Node-RED 電子寵物儀表板
- 三項環境數據折線圖
- Python CSV 歷史資料紀錄
- 環境數據統計
- 遞迴心情統計
- assert 自動化測試

### 3.1 寵物心情設定

| 心情 | 判斷條件 | LED 顏色 |
|---|---|---|
| 😡 Angry | CO₂ ≥ 1500 ppm | 紅色 |
| 🥱 Tired | 1000 ≤ CO₂ < 1500 ppm | 黃色 |
| 😢 Wet | CO₂ < 1000 ppm 且濕度 ≥ 75% | 藍色 |
| 😊 Happy | CO₂ < 1000 ppm 且濕度 < 75% | 綠色 |
| 😴 Sleeping | 使用者啟動睡眠模式 | 熄燈 |

系統優先判斷 CO₂ 濃度，再判斷濕度。

上述門檻為本專題的寵物心情設計參數，不作為正式健康或安全標準。

### 3.2 睡眠與起床模式

**Sleep**

- 停止感測器測量。
- 關閉 RGB LED。
- 暫停發布環境資料。
- Dashboard 顯示睡眠表情。
- 保留介面已接收的最後一次環境數值。
- 維持 MQTT 連線以接收控制指令。

**Wake**

- 重新啟動感測器。
- 恢復環境監測。
- 恢復 MQTT 資料發布。
- 依環境數據更新寵物心情與 LED 顏色。

## 4. 硬體設計

### 4.1 硬體爆炸圖

![AirPet Hardware Exploded View](docs/exploded_view.png)

圖一：AirPet Lumi 硬體零件與組裝關係示意圖。

### 4.2 零件清單（BOM）

| 零件 | 規格 | 數量 | 用途 |
|---|---|---|---|
| ESP32-S | 38 Pin | 1 | 主控制器 |
| SCD41 | CO₂、溫度、濕度感測器 | 1 | 環境監測 |
| RGB LED | 四腳共陰極 | 1 | 心情燈光 |
| 電阻 | 220Ω | 3 | LED 限流 |
| 麵包板 | 免焊式 | 1 | 電路組裝 |
| 杜邦線 | 電源及訊號連接 | 1 組 | 硬體接線 |
| USB 電源線 | 5V | 1 | 供電與程式傳輸 |

### 4.3 硬體接線表

| 元件 | 腳位 | ESP32-S 接線 |
|---|---|---|
| SCD41 | VCC | 3.3V |
| SCD41 | GND | GND |
| SCD41 | SCL | GPIO 22 |
| SCD41 | SDA | GPIO 21 |
| RGB LED | R | GPIO 25，串聯 220Ω |
| RGB LED | G | GPIO 26，串聯 220Ω |
| RGB LED | B | GPIO 27，串聯 220Ω |
| RGB LED | 共陰極 | GND |

SCD41 通訊設定：

- 通訊方式：I²C
- I²C 位址：0x62
- 通訊頻率：100 kHz
- 資料發布間隔：10 秒

## 5. 系統架構

### 5.1 系統架構圖

![AirPet System Architecture](docs/architecture.png)

圖二：AirPet Lumi 系統架構與資料處理流程。

系統由硬體感測、MQTT 通訊、Python 資料處理及 Node-RED 使用者介面組成。

ESP32 讀取感測器數值後，進行心情判斷與 LED 控制，再將資料轉換為 JSON 格式發布至 MQTT Broker。

Node-RED 訂閱環境資料並更新儀表板，Python 則負責接收資料、儲存 CSV 與統計分析。

### 5.2 網路架構圖

![AirPet Network Architecture](docs/network_architecture.png)

圖三：AirPet Lumi 網路連線與雙向通訊架構。

本專題使用手機熱點建立區域網路，並於 Windows 電腦上建立 Mosquitto MQTT Broker。

| 項目 | 設定 |
|---|---|
| 網路 | 手機 Wi-Fi 熱點 |
| MQTT Broker | Mosquitto |
| MQTT Port | 1883 |
| MQTT Protocol | MQTT 3.1.1 |
| Node-RED Port | 1880 |
| Node-RED Broker Host | 127.0.0.1 |
| ESP32 Broker Host | 電腦區域網路 IPv4 |

電腦與 ESP32 必須處於可互相通訊的網路環境。重新連接熱點後，應確認電腦 IPv4 位址是否改變。

## 6. MQTT 通訊規格

### 6.1 Topic 設計

| Topic | 發送端 | 接收端 | 用途 |
|---|---|---|---|
| D1546599/aita/esp32/airpet | ESP32 | Node-RED、Python | 環境資料 |
| D1546599/aita/esp32/airpet/control | Node-RED | ESP32 | 控制指令 |
| D1546599/aita/esp32/airpet/status | ESP32 | Node-RED | 寵物運作狀態 |

### 6.2 QoS 與 Retain

本專題使用 QoS 0，適合持續更新的環境監測資料，並降低通訊負擔。

Retain 設定為 false，避免舊的控制指令在裝置重新連線後被再次執行。

QoS 0 不保證每筆訊息一定送達，因此控制功能透過 ESP32 回傳的狀態確認執行結果。

### 6.3 環境資料格式

```json
{
  "device": "AirPet",
  "co2": 1152,
  "temperature": 22.89,
  "humidity": 74.14,
  "mood": "Tired"
}
```

### 6.4 控制指令

| Payload | 功能 |
|---|---|
| sleep | 進入睡眠模式 |
| wake | 恢復監測模式 |

### 6.5 狀態資料格式

```json
{
  "device": "AirPet",
  "mode": "sleep",
  "message": "AirPet is sleeping"
}
```

## 7. 專案目錄

```text
AirPet-Lumi/
├── README.md
├── .gitignore
├── docs/
│   ├── architecture.png
│   ├── network_architecture.png
│   └── exploded_view.png
├── esp32/
│   ├── main.py
│   └── wifi_config.example.py
├── node-red/
│   └── flow.json
└── src/
    ├── airpet_receiver.py
    ├── airpet_data.py
    ├── airpet_stats.py
    ├── test_airpet.py
    ├── pyproject.toml
    └── uv.lock
```

實際 Wi-Fi 密碼、MQTT 密碼、虛擬環境及本機歷史資料不公開上傳。

### 7.1 程式模組

| 檔案 | 功能 |
|---|---|
| esp32/main.py | 硬體控制、感測器讀取、MQTT 雙向通訊 |
| wifi_config.example.py | 連線設定範例 |
| airpet_receiver.py | MQTT 資料接收及 CLI 操作 |
| airpet_data.py | CSV 資料處理 |
| airpet_stats.py | 數值統計與遞迴心情統計 |
| test_airpet.py | assert 自動化測試 |
| flow.json | Node-RED 流程與儀表板設定 |

## 8. 安裝與執行方式

### 8.1 取得專案

```bash
git clone https://github.com/peiling26116/AirPet-Lumi.git
cd AirPet-Lumi
```

### 8.2 建立 Python 環境

本專題使用 uv 管理 Python 環境與套件。

```bash
cd src
uv sync
```

### 8.3 建立 MQTT Broker

安裝 Mosquitto，建立 MQTT 帳號及密碼檔案。

設定檔範例：

```conf
listener 1883
allow_anonymous false
password_file C:/Users/YourName/airpet_broker/passwords.txt
persistence false
log_type all
```

將 password_file 修改為實際密碼檔案位置。

Windows PowerShell 啟動方式：

```powershell
& "C:\Program Files\Mosquitto\mosquitto.exe" -c airpet.conf -v
```

執行前須位於設定檔所在的資料夾，並確認 Port 1883 未被其他程序占用。

Windows 防火牆須允許區域網路中的 ESP32 連入 MQTT Port。

本設定使用區域網路及帳號密碼驗證，未啟用 TLS，不應直接暴露於公共網路。

### 8.4 ESP32 設定

1. 使用 Thonny 連接 ESP32。
2. 確認已安裝 MicroPython 與 umqtt.simple。
3. 將 wifi_config.example.py 複製為 wifi_config.py。
4. 填入實際 Wi-Fi 與 MQTT 連線資訊。
5. 將 wifi_config.py 與 main.py 儲存至 ESP32。
6. 執行 main.py。

### 8.5 Node-RED 設定

安裝 Node-RED 與 Dashboard 套件：

```bash
npm install -g node-red
```

啟動 Node-RED：

```bash
node-red
```

開啟編輯介面：

http://127.0.0.1:1880

透過 Manage Palette 安裝 node-red-dashboard，並匯入 node-red/flow.json。

重新填寫 MQTT Broker 帳號與密碼，確認連線設定後按下 Deploy。

Dashboard 網址：

http://127.0.0.1:1880/ui

### 8.6 Python 資料接收與統計

在 src 資料夾執行：

```bash
uv run python airpet_receiver.py
```

依照 CLI 選單選擇功能：

| 選項 | 功能 |
|---|---|
| 1 | 即時監測與資料紀錄 |
| 2 | 歷史資料統計 |
| 3 | 離開程式 |

歷史資料儲存位置：

```text
data/airpet_history.csv
```

## 9. Dashboard 與資料統計

### 9.1 Node-RED Dashboard

Dashboard 提供以下功能：

- 電子寵物即時表情與背景顏色。
- CO₂、溫度、濕度數值顯示。
- 睡眠及起床控制按鈕。
- CO₂ 濃度折線圖。
- 溫度折線圖。
- 濕度折線圖。
- 最近 10 分鐘的環境變化。

環境資料約每 10 秒更新一次，睡眠期間暫停更新。

### 9.2 Python 資料紀錄

CSV 紀錄包含以下欄位：

| 欄位 | 內容 |
|---|---|
| time | 資料接收時間 |
| co2 | CO₂ 濃度 |
| temperature | 溫度 |
| humidity | 濕度 |
| mood | 寵物心情 |

Python 可針對歷史資料進行平均值、最大值、最小值及心情出現次數統計，並依日期分類資料。

### 9.3 遞迴函式

count_moods(data) 使用遞迴方式處理字串、串列及字典中的心情資料。

當資料為字串時，判斷是否為有效心情並完成該層統計；當資料為串列或字典時，繼續呼叫函式處理內部資料。

由於資料可能具有多層結構，遞迴可以使用相同的處理方式逐層取得心情資訊。

## 10. 課程技術應用

| 課程單元 | 專題應用 |
|---|---|
| W01 | Git、GitHub、uv 環境管理 |
| W02–W03 | CLI 輸入、輸出、數值格式化 |
| W04–W05 | 條件判斷、迴圈、心情控制 |
| W06–W07 | List、Dictionary、環境資料結構 |
| W09 | 函式、參數、回傳值、Docstring、assert |
| W10 | 遞迴心情統計 |
| W11 | Python 模組化與主程式進入點 |
| W12 | CSV 檔案處理與例外處理 |
| ESP32 | GPIO、I²C、感測器、RGB LED |
| MQTT | Publish、Subscribe、JSON |
| Node-RED | Dashboard、折線圖、遠端控制 |

## 11. 系統測試

### 11.1 功能測試

| 編號 | 測試項目 | 預期結果 | 實際結果 |
|---|---|---|---|
| T01 | Wi-Fi 連線 | 成功取得 IP | PASS |
| T02 | SCD41 感測 | 取得三項環境數值 | PASS |
| T03 | 心情判斷 | 正確回傳心情 | PASS |
| T04 | RGB LED | 顯示對應顏色 | PASS |
| T05 | MQTT Publish | 成功發布 JSON | PASS |
| T06 | MQTT Subscribe | 接收控制指令 | PASS |
| T07 | 自建 Broker | 裝置成功連線 | PASS |
| T08 | Dashboard | 即時更新數值與心情 | PASS |
| T09 | 折線圖 | 顯示三項環境變化 | PASS |
| T10 | Sleep | 暫停環境資料更新 | PASS |
| T11 | Wake | 恢復環境資料更新 | PASS |
| T12 | 睡眠資料保留 | 顯示最後一次數值 | PASS |
| T13 | CSV 紀錄 | 成功儲存資料 | PASS |

### 11.2 自動化測試

執行方式：

```bash
cd src
uv run python test_airpet.py
```

實際測試結果：

```text
PASS: calculate_stats
PASS: empty data
PASS: count_moods
PASS: empty moods
PASS: group_by_date
--------------------
All tests passed!
```

測試日期：2026/12/22

測試結果：5 項通過，0 項失敗。

## 12. 開發問題與除錯歷程

### 12.1 MQTT 雙向通訊失敗

開發初期使用課堂提供的 ClearSky MQTT Broker。

ESP32 可以發布資料，Node-RED 也可以接收，但由 Node-RED 發送控制指令時，ESP32 無法穩定接收。

曾嘗試檢查 Topic、QoS、Client ID 與帳號設定。測試發現 Client ID 的設定可能影響通訊結果，但由於沒有 Broker 端的完整紀錄，無法確認是否與伺服器權限設定有關。

### 12.2 Client ID 衝突

當 ESP32 與 Node-RED 同時使用完整學號作為 Client ID 時，ESP32 在執行 check_msg() 的過程中發生 OSError，導致程式停止。

將兩端設定為不同 Client ID 後，連線恢復。

因此推測原本的問題與 MQTT Client ID 重複造成的連線衝突有關。

### 12.3 自建 MQTT Broker

由於原本 Broker 的雙向通訊仍不穩定，後續改用 Windows 電腦自行建立 Mosquitto MQTT Broker。

完成帳號驗證、區域網路 IP 與防火牆設定後，ESP32、Node-RED 及 Python 成功連接至同一個 Broker，並完成雙向通訊測試。

### 12.4 Port 1883 衝突

重新啟動 Mosquitto 時曾發生 Port 1883 被占用的問題。

使用 netstat 與程序查詢指令確認占用 Port 的程序，避免重複啟動 Broker。

### 12.5 睡眠模式連線維持

睡眠期間不再發布環境資料，因此在程式中加入每 30 秒執行 MQTT Ping 的機制，以維持連線。

### 12.6 Dashboard 數值保留

初期切換睡眠模式時，Dashboard 的環境數值會變成空白。

後續修改介面的資料保留邏輯，使睡眠狀態能顯示最後一次接收的環境數值。

### 12.7 Node-RED 舊 Broker 設定

匯出 Node-RED 流程時，發現其中仍包含舊的 MQTT Broker 設定。

將控制監看節點統一改為 AirPet Local Broker，重新部署及匯出，並確認匯出檔案只包含目前使用的 Broker。

## 13. 已知限制與未來展望

### 已知限制

- 目前主要使用區域網路，尚未部署至公共網路。
- 電腦須保持 MQTT Broker 與 Node-RED 運作。
- 電腦 IP 可能因重新連線而改變。
- MQTT 尚未啟用 TLS 加密。
- 網路中斷後可能需要手動重新執行程式。
- 尚未完成長時間睡眠及長期連續運作的完整穩定性測試。
- Dashboard 的最後數值保留不等同於永久資料儲存。
- 心情門檻為專題設計參數，並非正式空氣品質安全標準。

### 未來展望

- 增加 MQTT 自動重新連線機制。
- 加入 LWT 離線狀態通知。
- 支援多裝置環境監測。
- 增加使用者自訂心情門檻。
- 改善長期歷史資料視覺化。
- 設計專屬電子寵物外殼。
- 增加 TLS 加密與遠端安全存取。

## 14. 參考資料

- 基礎程式設計（一）課堂教材。
- ESP32 與 MQTT 課堂實作教材。
- MicroPython 官方文件：https://docs.micropython.org/
- Sensirion SCD4x 感測器技術文件：https://sensirion.com/
- Eclipse Mosquitto：https://mosquitto.org/
- Node-RED 官方文件：https://nodered.org/docs/
- Python 官方文件：https://docs.python.org/3/
- uv 官方文件：https://docs.astral.sh/uv/

## 15. AI 使用聲明

本專題使用 ChatGPT 協助以下開發項目：

- 專題發想與設計方向規劃。
- MQTT Client ID 衝突問題分析與排除。
- 協助重新架設 Mosquitto MQTT Broker。
- Node-RED Dashboard 介面美編與版面配置。
- 協助完成 Python 環境資料紀錄功能。
- 生成系統流程圖、網路架構圖及硬體爆炸圖。

上述內容皆經由本人實際操作、測試及確認，並依照專題需求進行調整。AI 生成的硬體爆炸圖僅作為組裝示意，實際接線以硬體接線表為準。

## 16. 結語

AirPet Lumi 將環境監測與電子寵物結合，讓原本抽象的環境數據轉換成具有情緒的互動資訊。

透過本專題學習如何整合 Python、ESP32、感測器、MQTT、Node-RED 與 GitHub，並在實際開發過程中練習問題分析、除錯、模組化設計及系統測試。

**AirPet Lumi — 空氣有情緒，呼吸有溫度。**