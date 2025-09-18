def gcd(x, y):
    if y == 0:
        return x
    else:
        return gcd(y, x % y)
def lcm(x, y):
    return (x * y) // gcd(x, y)
def posint(prompt):
    while True:
        try:
            num = int(input(prompt))
            if num > 0:
                return num
            else:
                print("Please enter a positive integer greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

print('LCM')
x = posint("Enter a value for x: ")
y = posint("Enter a value for y: ")

print(f"The LCM of {x} and {y} is = {lcm(x, y)}")