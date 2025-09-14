Python 3.13.7 (v3.13.7:bcee1c32211, Aug 14 2025, 19:10:51) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> # Write a python function to find the factorial of a number. 
... def factorial(n):
...      if n==0 or n==1:
...          return 1
...      return n*factorial(n-1)
