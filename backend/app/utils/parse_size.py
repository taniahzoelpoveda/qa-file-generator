import re

def parse_size(size_str: str) -> int:
    
    if not size_str:
        raise ValueError("Size is required")

    size_str = size_str.strip().lower()

    match = re.match(r'^(\d+(?:\.\d+)?)(kb|mb|gb|b)$', size_str)

    if not match:
        raise ValueError("Invalid size format (e.g. 10mb, 500kb)")

    value, unit = match.groups()
    value = float(value)

    multipliers = {
        "b": 1,
        "kb": 1024,
        "mb": 1024 ** 2,
        "gb": 1024 ** 3
    }

    return int(value * multipliers[unit])