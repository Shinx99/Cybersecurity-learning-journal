#!/usr/bin/env python3
"""Count failed SSH logins per source IP from a local auth log (defensive use)."""
import argparse
import re
from collections import Counter

PATTERN = re.compile(r"Failed password .* from (\d+\.\d+\.\d+\.\d+)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logfile", help="path to auth log, e.g. /var/log/auth.log")
    parser.add_argument("-n", "--top", type=int, default=10, help="how many IPs to show")
    args = parser.parse_args()

    counts = Counter()
    with open(args.logfile, errors="ignore") as f:
        for line in f:
            m = PATTERN.search(line)
            if m:
                counts[m.group(1)] += 1

    for ip, n in counts.most_common(args.top):
        print(f"{ip:<16} {n}")


if __name__ == "__main__":
    main()
