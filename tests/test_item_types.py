"""Run with: PYTHONPATH=. python3 tests/test_item_types.py (or pytest)."""

from pycalaos.item import new_item
from pycalaos.item.common import Default
from pycalaos.item.io import Scenario


def _data(type_):
    return {
        "id": "io_4",
        "gui_type": "scenario",
        "io_type": "inout",
        "name": "Jeux vidéo",
        "type": type_,
        "var_type": "bool",
        "visible": "true",
        "state": "false",
    }


def test_auto_scenario_lowercase_type_is_a_scenario():
    assert isinstance(new_item(_data("scenario"), None, None), Scenario)


def test_scenario_type_is_a_scenario():
    assert isinstance(new_item(_data("Scenario"), None, None), Scenario)


def test_unknown_type_falls_back_to_default():
    assert type(new_item(_data("NoSuchType"), None, None)) is Default


if __name__ == "__main__":
    test_auto_scenario_lowercase_type_is_a_scenario()
    test_scenario_type_is_a_scenario()
    test_unknown_type_falls_back_to_default()
    print("ok")
