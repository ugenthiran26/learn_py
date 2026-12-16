# map, filter, reduce
from functools import reduce

numbers = [1, 2, 3, 4, 5]

#map
squared = list(map(lambda x: x**2, numbers))
print(squared)

#filter
even_numbers = list(filter(lambda x: x%2==0, numbers))
print(even_numbers)

#reduce
total = reduce(lambda x, y: x+y, numbers)
print(total)