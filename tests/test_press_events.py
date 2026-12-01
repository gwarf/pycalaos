"""Run with: PYTHONPATH=. python3 tests/test_press_events.py (or pytest)."""

from pycalaos.item.common import Event
from pycalaos.item.io import (
    InputSwitchLongPress,
    InputSwitchTriple,
)
from pycalaos.item.io import (
    InputSwitchLongPressState as L,
)
from pycalaos.item.io import (
    InputSwitchTripleState as T,
)


def _item(cls):
    data = {
        "id": "i",
        "gui_type": "x",
        "io_type": "input",
        "name": "n",
        "type": "t",
        "var_type": "int",
        "visible": "true",
        "state": "0",
    }
    return cls(data, None, None)


def _events(item, raw_states):
    return [Event(item)._state for raw in raw_states if item.internal_from_event(raw)]


def test_triple_reports_repeated_presses():
    got = _events(_item(InputSwitchTriple), ["2", "2", "0", "3", "1"])
    assert got == [T.DOUBLE, T.DOUBLE, T.TRIPLE, T.SINGLE], got


def test_long_press_reports_repeated_presses():
    got = _events(_item(InputSwitchLongPress), ["2", "2", "0", "1"])
    assert got == [L.LONG, L.LONG, L.SHORT], got


if __name__ == "__main__":
    test_triple_reports_repeated_presses()
    test_long_press_reports_repeated_presses()
    print("ok")
