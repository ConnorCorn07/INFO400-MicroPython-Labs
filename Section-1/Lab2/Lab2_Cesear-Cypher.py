# Lab 2 - Caesar cipher

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numtot = 26

text = input("Enter a string: ")
result = ""
    
    
for ch in text:
    if ch.isdigit():
        raise ValueError("Input can't contain numbers") #this is what i found on stack overflow. "ValueError"
    if ch in lower:
        result += lower[lower.find(ch) - 3]
    elif ch in upper:
        result += upper[upper.find(ch) - 3]
    else:
        result += ch

print(result)
