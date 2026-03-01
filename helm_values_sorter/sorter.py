import warnings

from .exceptions import InvalidStructureError


def sort_values(default: dict, values: dict):
    return _sort_dict(default, values, path=[])


def _sort_dict(default: dict, values: dict, path):
    result = {}

    # Sort keys according to default
    for key in default:
        if key in values:
            default_val = default[key]
            value_val = values[key]

            if isinstance(default_val, dict):
                if not isinstance(value_val, dict):
                    raise InvalidStructureError(
                        f"Key '{'.'.join(path + [key])}' expected mapping"
                    )
                result[key] = _sort_dict(
                    default_val,
                    value_val,
                    path + [key],
                )
            else:
                result[key] = value_val

    # Append unknown keys (preserve input order)
    for key in values:
        if key not in default:
            warnings.warn(
                f"Unknown key '{'.'.join(path + [key])}' not present in default",
                UserWarning,
                stacklevel=2,
            )
            result[key] = values[key]

    return result
