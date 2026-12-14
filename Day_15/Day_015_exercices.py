examples = [
    "print(age)",
    "[1, 2, 3][5]",
    "import maths",
    "import math; math.PI",
    "{'name': 'Asab'}['country']",
    "4 + '3'",
    "from math import power",
    "int('12a')",
    "1 / 0",
]

for code in examples:
    try:
        exec(code)
    except Exception as error:
        print(type(error).__name__, ':', error)
