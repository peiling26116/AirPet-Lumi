# AirPet｜會呼吸的電子寵物 Lumi

> 空氣有情緒，呼吸有溫度。

## 一、專題介紹

本專題為基礎程式設計（一）期末專題，結合 ESP32、CO₂ 感測器、RGB LED、Python、MQTT 與 Node-RED，打造一隻能夠根據環境空氣品質改變心情的電子寵物 Lumi。

透過電子寵物的互動方式提醒使用者注意室內空氣品質，養成定期通風的習慣。

## 二、主要功能

- 即時 CO₂、溫度及濕度監測
- 四種寵物心情判斷
- RGB LED 心情顏色顯示
- MQTT 雙向資料傳輸
- 自建 Mosquitto MQTT Broker
- 遠端睡覺與起床控制
- Node-RED 電子寵物儀表板
- Python 環境資料紀錄

## 三、心情設定

| 心情 | 判斷條件（依優先順序） | LED 顏色 |
| --- | --- | --- |
| Angry | CO₂ ≥ 1500 ppm | 紅色 |
| Tired | CO₂ ≥ 1000 ppm | 黃色 |
| Wet | 濕度 ≥ 75% | 藍色 |
| Happy | 以上條件皆不成立 | 綠色 |

上述門檻為本專題的寵物心情判斷設定，並非正式的健康標準。

## 四、開發工具

- ESP32-S
- MicroPython
- Python
- Thonny
- Visual Studio Code
- MQTT Explorer
- Eclipse Mosquitto
- Node-RED
- Git / GitHub
- uv

## 五、開發者

- 姓名：蔣沛凌（Penny）
- 學號：D1546599
- 學校：逢甲大學
- 學程：人工智慧技術與應用學士學位學程
- 課程：基礎程式設計（一）

## 六、開發狀態

目前已完成硬體感測、心情判斷、自建 MQTT Broker 與基本雙向控制測試，正在進行儀表板及資料紀錄功能的最終整合。


\## 三、心情設定



| 心情 | 判斷條件（依優先順序） | LED 顏色 |

|---|---|---|

| Angry | CO₂ ≥ 1500 ppm | 紅色 |

| Tired | CO₂ ≥ 1000 ppm | 黃色 |

| Wet | 濕度 ≥ 75% | 藍色 |

| Happy | 以上條件皆不成立 | 綠色 |



上述門檻為本專題的寵物心情判斷設定。



\## 四、開發工具



\- ESP32-S

\- MicroPython

\- Python

\- Thonny

\- Visual Studio Code

\- MQTT Explorer

\- Eclipse Mosquitto

\- Node-RED

\- Git / GitHub

\- uv



\## 五、開發者



\- 學校：逢甲大學

\- 學程：人工智慧技術與應用學士學位學程

\- 學號：D1546599

\- 姓名：蔣沛凌

\- 課程：基礎程式設計（一）



\## 六、開發狀態



目前已完成硬體感測、心情判斷、自建 MQTT Broker 與基本雙向控制測試，正在處理儀表板及資料紀錄功能的最終整合。

