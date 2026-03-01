from pathlib import Path

import pytest

from helm_values_sorter.exceptions import InvalidStructureError, InvalidYamlError
from helm_values_sorter.sorter import sort_values
from helm_values_sorter.yaml_loader import load_yaml

BASE = Path(__file__).parent


def test_basic():
    case_dir = BASE / "test_basic"
    default = load_yaml(case_dir / "default.yaml")
    values = load_yaml(case_dir / "values.yaml")
    expected = load_yaml(case_dir / "expected.yaml")

    result = sort_values(default, values)
    assert result == expected


def test_subset():
    case_dir = BASE / "test_subset"
    default = load_yaml(case_dir / "default.yaml")
    values = load_yaml(case_dir / "values.yaml")
    expected = load_yaml(case_dir / "expected.yaml")

    result = sort_values(default, values)
    assert result == expected


def test_type_mismatch():
    case_dir = BASE / "test_type_mismatch"
    default = load_yaml(case_dir / "default.yaml")
    values = load_yaml(case_dir / "values.yaml")

    with pytest.raises(InvalidStructureError):
        sort_values(default, values)


def test_yaml_invalid():
    case_dir = BASE / "test_yaml_invalid"
    values_path = case_dir / "values.yaml"

    with pytest.raises(InvalidYamlError):
        load_yaml(values_path)


def test_unknown_key():
    case_dir = BASE / "test_unknown_key"
    default = load_yaml(case_dir / "default.yaml")
    values = load_yaml(case_dir / "values.yaml")
    expected = load_yaml(case_dir / "expected.yaml")

    with pytest.warns(UserWarning, match=r"Unknown key 'charlie' not present in default"):
        result = sort_values(default, values)

    assert result == expected
