"""
PSEUDOCODE

Create a file.
Write text.
Read text.
"""

with open("notes.txt", "w") as file:
    file.write("Hello World")

with open("notes.txt", "r") as file:
    print(file.read())
    
