from functools import reduce

from utility import *


def pparse(filename):
    return [int(l) for l in Path(filename).read_text().splitlines()]


def p1(filename):
    result = 0
    data = pparse(filename)
    col = chalk.red if "s" not in filename else chalk.green
    result = reduce(
        lambda x, acc: x * acc, [x[0] for x in Counter(data).most_common(3)], 1
    )
    print(col(f"part1 {result}"))


def p2(filename):
    result = 0
    data = pparse(filename)
    col = chalk.red if "s" not in filename else chalk.green
    c = sorted(Counter(data).items(), key=lambda x: x[1], reverse=False)
    result = reduce(lambda x, acc: x * acc, [x[0] for x in c[:3]], 1)
    print(col(f"part1 {result}"))


print(pparse("input/01s"))

p1("input/01s")
p1("input/01")

p2("input/01s")
p2("input/01")
