# Lab 4 - XOR two strings together 



def xor_strings(text, key):
    result = ""

    for i in range(len(text)):
        # repeats the 2nd string when it's shorter
        k = key[i % len(key)]
        result += chr(ord(text[i]) ^ ord(k))

    return result


text = input("Enter the first string: ")
key = input("Enter the second string: ")


result = xor_strings(text, key)

# XOR output, just incase
for ch in result:
    print(ord(ch), end=" ")
print()