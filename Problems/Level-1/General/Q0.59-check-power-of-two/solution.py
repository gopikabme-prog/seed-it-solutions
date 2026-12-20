"""
Problem: Q0.59 - Check Power of Two
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-20
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    print("YES" if n > 0 and (n & (n-1))==0 else "NO")

if __name__ == '__main__':
    main()
