from io import StringIO
from pathlib import Path

from ruamel.yaml import YAML

from .exceptions import InvalidYamlError

# Use default round-trip mode so key order is preserved
_yaml = YAML()
_yaml.default_flow_style = False


def load_yaml(path: Path):
    try:
        with path.open("r") as f:
            data = _yaml.load(f)
    except Exception as e:
        raise InvalidYamlError(str(e)) from e

    return data


def dump_yaml(data, path: Path):
    with path.open("w") as f:
        _yaml.dump(data, f)


def serialize_yaml(data) -> str:
    """
    Serialize YAML to a normalized string representation.
    Used for order-sensitive comparison.
    """
    buf = StringIO()
    _yaml.dump(data, buf)
    return buf.getvalue()
