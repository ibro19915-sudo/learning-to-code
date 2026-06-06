"""
PSEUDOCODE

Try converting text to number.
Catch error.
"""

try:
    number = int("abc")
except ValueError:
    print("Conversion failed")
    