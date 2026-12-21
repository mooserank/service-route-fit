"""Visit and travel times in whole minutes.

>>> remaining(120, 90, 20, 10)
0
>>> remaining(120, 90, 40, 10)
-20
>>> remaining(60, 30, 10, 5)
15
"""


def remaining(gap, visit, travel, reserve):
    return gap - visit - travel - reserve


def run(args):
    if args.fast > args.slow:
        parser.error("fast travel cannot exceed slow travel")
    limit = args.gap - args.visit - args.reserve
    if limit < 0:
        print("Even a visit with no travel needs more time.")
    else:
        print(f"Round-trip travel limit: {limit} min")
    for name, travel in [("Fast", args.fast), ("Slow", args.slow)]:
        left = remaining(args.gap, args.visit, travel, args.reserve)
        print(f"{name}: {abs(left)} min " + ("short" if left < 0 else "to spare"))

import argparse


def nonnegative(value):
    result = int(value)
    if result < 0:
        raise argparse.ArgumentTypeError("use a nonnegative whole number")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare a new service stop against two travel estimates and a crew’s remaining time.")
    parser.add_argument("gap", type=nonnegative)
    parser.add_argument("visit", type=nonnegative)
    parser.add_argument("fast", type=nonnegative)
    parser.add_argument("slow", type=nonnegative)
    parser.add_argument("reserve", type=nonnegative)
    run(parser.parse_args())
