# import numpy as np
"""
Module: index.py
Summary:
    Demonstrates several small examples (commented) and prints a vertical bar-chart
    made of asterisks from a list of integer heights.
Behavior:
    - Uses list `a` of non-negative integers as column heights.
    - Computes `row = max(a)` and iterates each row from top to bottom.
    - For each column value `j` in `a`, prints "*" when that column reaches
      the current row, otherwise prints a space.
    - Uses print(..., end="") to avoid automatic newlines between characters,
      and prints a newline after each row.
Variables:
    a (list[int]): column heights (e.g., [3,2,0,5])
    col (int): number of columns (len(a))
    row (int): maximum column height (max(a))
Algorithm:
    For i in range(row):
        For each column value j in a:
            If row - j <= i: output "*" (no newline)
            Else: output " " (no newline)
        Output a newline to move to the next row.
Specifier for controlling spaces/newlines:
    - To avoid newline after a print and control trailing text: use end parameter,
      e.g., print("*", end="") or to add a blank line between rows use end="\\n\\n".
    - To set the separator between multiple print arguments use sep, e.g., print(a, b, sep=" ").
    - To insert an explicit blank line between lines you can also call print() once between rows.
"""
# print('np.__version__=', np.__version__) 

# import os
# p=os.getcwd()
# print('p=', p)
# os.mkdir('TempDir')

# for i in range(1,5):
#     print("*" * i)

# //////////////////////////////////////////////////////////////////////////////////

# Name=input("What is your name? ")

# with open(Name +".py", "w") as file:
#     file.write("Hello "+Name)
#     print("File created successfully with name: " + Name + ".py")

# print starts in graphical way using array/////////////////////////////////////////

# a=[3,2,0,5]
# for i in range(max(a)):
#     for j in range(len(a)):
#         if a[j]>=max(a)-i:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# OR

a=[3,2,0,5]
col=len(a)
row=max(a)
for i in range(row):
    for j in a:
        if row-j<=i:
            print("*", end="")
        else:
            print(" ", end="")
    print()


