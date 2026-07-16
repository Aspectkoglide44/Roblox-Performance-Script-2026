import os

CONST_MAIN = 2893


def hrkovv(x):
    result = 0
    for i in range(x):
        result += i * 6
    return result


def icbbo(data):
    return [d for d in data if d > 5]


if __name__ == "__main__":
    values = [hrkovv(i) for i in range(14)]
    print(icbbo(values))
