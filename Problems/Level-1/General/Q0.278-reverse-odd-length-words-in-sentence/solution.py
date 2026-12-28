"""
Problem: Q0.278 - Reverse Odd Length Words in Sentence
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
    s = input()
    words = s.split()
  
    result = []
    for word in words:
        if len(word) % 2 != 0:
           result.append(word[::-1])
        else:
            result.append(word)
          
    print(" ".join(result))

if __name__ == '__main__':
    main()
