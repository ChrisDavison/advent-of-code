from itertools import cycle

from utility import *


def pparse(filename):
    return None


def p1(filename):
    result = 0
    sequence = "roygbv"
    indices = {k: i for i, k in enumerate(sequence)}
    N = 6  # length of repeat sequence
    distance = 0
    for letter in filename:
        print(letter)
        print(indices)
    col = chalk.red if "s" not in filename else chalk.green
    print(col(f"part1 {result}"))


def p2(filename):
    result = 0
    data = pparse(filename)
    col = chalk.red if "s" not in filename else chalk.green
    print(col(f"part1 {result}"))


print(pparse("input/02s"))

# p1("input/02s")
p1("roygbv")
# p1("vbgyor")
# p1("vvvvvv")
# p1("input/02")

# p2("input/02s")
# p2("input/02")
