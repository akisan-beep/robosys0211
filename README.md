# robosys0211
# battery_state_tools

ROS 2のバッテリー情報をCSVファイルに記録するパッケージです。

## 機能

`battery_logger` ノードが `/battery_state` トピックを購読します。受信した `sensor_msgs/msg/BatteryState` から、時刻、充電率、電圧、電流を `battery.csv` に記録します。

## 必要なもの

- ROS 2（`rclpy` と `sensor_msgs` を含む環境）
- `colcon`

## ビルドと実行

このリポジトリをROS 2ワークスペースの `src` ディレクトリに置いて実行します。

```bash
cd ~/ros2_ws
colcon build --packages-select battery_state_tools
source install/setup.bash
ros2 run battery_state_tools battery_logger
