

shift = __import__("Lab3_Caesar-Cipher-offset").shift
xor_strings = __import__("Lab4_XOR-Strings").xor_strings

passed = 0
failed = 0


def check(name, actual, expected):
    global passed, failed
    if actual == expected:
        print("PASS:", name)
        passed += 1
    else:
        print("FAIL:", name, "- expected", repr(expected), "got", repr(actual))
        failed += 1
