"""
Problem: Q0.271 - Print Duplicate Characters in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    s = input().lower()
  
    result = []
    for ch in s:
        if ch != ' 'and s.count(ch)> 1 and ch not in result:
            result.append(ch)

    print(*result)

if __name__ == '__main__':
    main()
