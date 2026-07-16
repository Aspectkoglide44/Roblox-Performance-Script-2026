import os

CONST_ENGINE = 4012


def aydng(x):
    result = 0
    for i in range(x):
        result += i * 4
    return result


def uhma(data):
    return [d for d in data if d > 38]


if __name__ == "__main__":
    values = [aydng(i) for i in range(15)]
    print(uhma(values))
