"""
Problem: Q0.56 - Sum of Factorials from 1 to N
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-20
Language: python
"""

import sys
def main():
    data=sys.stdin.read().strip ()
    if not data:
        return
    n=int(data.split()[0])
    fact=1
    total=0
    for i in range(1,n+1):
        fact*=i
        total+=fact
    print(total)
if __name__ == '__main__':
    main()
