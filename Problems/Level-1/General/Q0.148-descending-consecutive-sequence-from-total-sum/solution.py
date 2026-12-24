"""
Problem: Q0.148 - Descending Consecutive Sequence from Total Sum
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-24
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    n=int(input())
    a=list(map(int,input().split()))

    total=sum(a)

    result=[total-x for x in a]

    print(*result)

if __name__ == '__main__':
    main()
