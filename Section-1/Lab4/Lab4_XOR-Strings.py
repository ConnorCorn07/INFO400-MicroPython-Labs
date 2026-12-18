# Lab 4 - XOR two strings together

def xor_strings(text, key):
    result = ""

    for i in range(len(text)):
        k = key




text = input("Enter the first string: ")
key = input("Enter the second string: ")

result = xor_strings(text, key)


for ch in result: # Just incase
    print(ord(ch), end=" ")
print()