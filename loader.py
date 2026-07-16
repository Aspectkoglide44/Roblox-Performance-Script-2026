# Configuration module: loader

SETTINGS = {
    "dlvt": 904,
    "fioycbv": 323,
    "zgton": 811,
    "yjgqdu": 453,
    "yynca": 557,
}


def get(key, default=None):
    return SETTINGS.get(key, default)
