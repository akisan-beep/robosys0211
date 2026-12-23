# Copyright (c) 2026 battery_state_tools contributors
# SPDX-License-Identifier: MIT

import csv
from pathlib import Path

FIELDS = ["timestamp", "percentage", "voltage", "current", "capacity", "present"]


def append_battery_state(path, timestamp, message):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    needs_header = not path.exists() or path.stat().st_size == 0

    with path.open("a", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)

        if needs_header:
            writer.writeheader()

        writer.writerow({
            "timestamp": timestamp,
            "percentage": message.percentage,
            "voltage": message.voltage,
            "current": message.current,
            "capacity": message.capacity,
            "present": message.present,
        })
