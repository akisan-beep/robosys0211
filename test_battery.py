# Copyright (c) 2026 battery_state_tools contributors
# SPDX-License-Identifier: MIT

import csv
from types import SimpleNamespace

from battery_state_tools.csv_logger import FIELDS, append_battery_state


def test_writes_header_and_battery_samples(tmp_path):
    target = tmp_path / "nested" / "battery.csv"
    message = SimpleNamespace(percentage=0.75, voltage=12.4, current=-0.3, capacity=2.0, present=True)
    append_battery_state(target, "1.000000000", message)
    append_battery_state(target, "2.000000000", message)
    with target.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert FIELDS == list(rows[0])
    assert len(rows) == 2
    assert rows[0]["percentage"] == "0.75"
    assert rows[1]["timestamp"] == "2.000000000"
