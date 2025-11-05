numbers = [1, 2, 3, 4, 5]

# Square numbers using lambda + map
squares = list(map(lambda x: x ** 2, numbers))
print(squares)
# Filter odd numbers
odds = [n for n in numbers if n % 2 != 0]
print(odds)
