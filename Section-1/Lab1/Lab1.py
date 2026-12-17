# Lab 1 - letter case checker (MicroPython)

text = input("Enter a string: ")

for ch in text:
    if ch.isalpha():
        upper = ch.isupper()
        if upper:
            toggled = ch.lower()
        else:
            toggled = ch.upper()
        print(upper, ch.lower(), ch.upper(), toggled)
