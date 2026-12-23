# Copyright (c) 2026 Akito Hanawa
# SPDX-License-Identifier: MIT

from setuptools import setup

package_name = "battery_state_tools"

setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Akito Hanawa",
    maintainer_email="s25c1080qw@chibatech.ac.jp",
    description="Record ROS 2 battery state messages to CSV.",
    license="MIT",
    entry_points={
        "console_scripts": [
            "battery_logger = battery_state_tools.battery_logger:main",
        ],
    },
)
