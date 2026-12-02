# set basics practice

colors = {"red", "green", "blue", "red"}
print("colors:", colors)   # duplicate red is removed
print("type:", type(colors))

# empty set (use set(), not {})
empty = set()
print("empty set:", empty, type(empty))

# length
print("total colors:", len(colors))

# check if item is there
if "green" in colors:
    print("green is in the set")

# add one item
colors.add("yellow")
print("after add:", colors)

# add many items
colors.update(["pink", "black"])
print("after update:", colors)

# remove
colors.remove("black")        # error if item not found
print("after remove:", colors)

colors.discard("white")       # no error if item not found
print("after discard:", colors)

item = colors.pop()           # removes a random item
print("popped:", item)
print("now:", colors)

# loop (order is not fixed)
print("all colors:")
for c in colors:
    print(c)

# set from a list (removes duplicates)
nums = [1, 2, 2, 3, 3, 3, 4]
unique = set(nums)
print("unique numbers:", unique)

# set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("a =", a)
print("b =", b)
print("union:", a | b)                  # all items
print("intersection:", a & b)           # common items
print("difference a-b:", a - b)         # only in a
print("symmetric diff:", a ^ b)         # not common

# same using methods
print("union:", a.union(b))
print("common:", a.intersection(b))
print("only in a:", a.difference(b))

# subset check
x = {1, 2}
print("x subset of a:", x.issubset(a))
print("a superset of x:", a.issuperset(x))

# disjoint check
p = {10, 20}
print("a and p no common:", a.isdisjoint(p))

# max, min, sum
print("highest:", max(a))
print("lowest:", min(a))
print("total:", sum(a))

# sorted gives a list
print("sorted:", sorted(b))

# clear
b.clear()
print("after clear:", b)
