# Lab 3 - Caesar cipher with an offset

from pydoc import text


lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def shift(text, offset=13):
    # Stop if the text has any numbers in it
    for ch in text:
        if ch.isdigit():
            raise ValueError("Input can't contain numbers")
        
    result = ""

        for ch in text:
            if ch in lower:
                result += lower[(lower.find(ch) + offset) % 26]
            elif ch in upper:
                result += upper[(upper.find(ch) + offset) % 26]
            else:
                result += ch

    return result

text = input("Enter a string: ")
offset = input("Enter an offset (press Enter for 13): ")
