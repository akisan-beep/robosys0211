#!/usr/bin/env python3
# Copyright (c) 2026 battery_state_tools contributors
# SPDX-License-Identifier: MIT

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import BatteryState

from battery_state_tools.csv_logger import append_battery_state


class BatteryLogger(Node):
    def __init__(self):
        super().__init__("battery_logger")
        self.csv_path = "battery.csv"
        self.subscription = self.create_subscription(
            BatteryState,
            "/battery_state",
            self.save_battery_state,
            10,
        )
        self.get_logger().info("バッテリー情報の記録を開始しました")

    def save_battery_state(self, message):
        now = self.get_clock().now().to_msg()
        timestamp = f"{now.sec}.{now.nanosec:09d}"
        append_battery_state(self.csv_path, timestamp, message)
        self.get_logger().info(
            f"充電率: {message.percentage * 100:.1f}% "
            f"電圧: {message.voltage:.2f} V"
        )


def main(args=None):
    rclpy.init(args=args)
    node = BatteryLogger()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
