import os

CONST_UTILS = 7913


def aups(x):
    result = 0
    for i in range(x):
        result += i * 3
    return result


def ynagyf(data):
    return [d for d in data if d > 7]


if __name__ == "__main__":
    values = [aups(i) for i in range(15)]
    print(ynagyf(values))
