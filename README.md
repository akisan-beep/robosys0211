# battery_state_tools

ROS 2のバッテリー情報をCSVファイルに記録するパッケージです。

## 機能

`battery_logger` ノードが `/battery_state` トピックを購読し、受信した `sensor_msgs/msg/BatteryState` の値を `battery.csv` に追記します。

CSVには、ROS時刻、充電率、電圧、電流、容量、バッテリーの有無を記録します。充電率はメッセージの値（通常は0.0〜1.0）のまま保存します。

このパッケージは実機のバッテリーを直接読み取りません。実機で使う場合は、バッテリー情報を `/battery_state` に配信するROS 2ノードやドライバーが必要です。

## 必要な環境

- ROS 2（`rclpy` と `sensor_msgs` が利用できる環境）
- `colcon`
- Python 3
- 動作確認環境：ROS 2 Jazzy、Ubuntu 24.04.5 LTS、Python 3.12.3

## ビルド

ROS 2ワークスペースの `src` ディレクトリにリポジトリをcloneします。

```bash
$ mkdir -p ~/ros2_ws/src
$ cd ~/ros2_ws/src
$ git clone https://github.com/akisan-beep/robosys0211.git
$ cd ..
$ colcon build --packages-select battery_state_tools
$ source install/setup.bash
```

## 実行

```bash
$ ros2 run battery_state_tools battery_logger
```

ノードを停止するには `Ctrl+C` を押します。CSVファイルは、コマンドを実行したディレクトリに `battery.csv` という名前で作成されます。

## 動作確認

実機のバッテリー情報がなくても、別の端末からテスト値を送って通信を確認できます。記録ノードを起動したまま、別の端末で次を実行してください。

```bash
$ cd ~/ros2_ws
$ source install/setup.bash
$ ros2 topic pub --once /battery_state sensor_msgs/msg/BatteryState "{percentage: 0.7, voltage: 12.3, current: -0.2}"
```

記録ノード側に充電率 `70.0%`、電圧 `12.30 V` が表示され、`battery.csv` にデータ行が追加されれば通信と記録は成功です。

## テスト

リポジトリのディレクトリで実行します。

```bash
$ python3 -m pytest -q
```

GitHub Actionsでもpushとpull requestのたびにテストを実行します。

## ライセンス

MIT License。詳細は [LICENSE](LICENSE) を参照してください。

Copyright (c) 2026 Akito Hanawa
