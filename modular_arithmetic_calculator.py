# modular addition
def mod_add(a, b, m):
    return (a + b) % m

# modular subtraction
def mod_sub(a, b, m):
    return (a - b) % m

# modular multiplication
def mod_mul(a, b, m):
    return (a * b) % m

# modular exponentiation
def mod_pow(a, b, m):
    result = 1
    for i in range(b):
        result = (result * a) % m
    return result


print("               Modular Arithmetic Calculator                ")
print("------------------------------------------------------------")

a = int(input("\nEnter first number (a): "))
b = int(input("Enter second number (b): "))
m = int(input("Enter modulus (m): "))

print("\nResults:")
print(f"(a + b) mod m = {mod_add(a, b, m)}")
print(f"(a - b) mod m = {mod_sub(a, b, m)}")
print(f"(a * b) mod m = {mod_mul(a, b, m)}")
print(f"(a ^ b) mod m = {mod_pow(a, b, m)}")
