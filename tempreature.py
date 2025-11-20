import sys

if len(sys.argv) == 2:
    temp = sys.argv[1]
    print("User provided input value:")
else:
    print("No input given - using default value:")
    temp = "25"

if eval(temp) < 15:
    print("Cold")
elif 15 <= eval(temp) <= 30:
    print("Normal")
else:
    print("Hot")
