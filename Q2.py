a = 10
b = 10

# Both values are same so both have same memory addresses.
print(id(a))
print(id(b))

a = [10]
b = [10]

# Both values have diff list so both have diff memory addresses.
print(id(a))
print(id(b))
