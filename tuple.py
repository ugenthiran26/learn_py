# tuple basics practice

days = ("Mon", "Tue", "Wed", "Thu", "Fri")
print("days:", days)
print("type:", type(days))

# access
print("first day:", days[0])
print("last day:", days[-1])

# slicing
print("first three:", days[:3])
print("last two:", days[-2:])

# length
print("total days:", len(days))

# check if item is there
if "Wed" in days:
    print("Wed is in the tuple")

# loop
print("all days:")
for d in days:
    print(d)

# loop with index
for i in range(len(days)):
    print(i, days[i])

# count and index
nums = (4, 7, 2, 7, 9, 7)
print("nums:", nums)
print("count of 7:", nums.count(7))
print("index of 9:", nums.index(9))

# max, min, sum
print("highest:", max(nums))
print("lowest:", min(nums))
print("total:", sum(nums))

# single item tuple (comma is needed)
single = (5,)
print("single:", single, type(single))

# tuple without brackets
point = 10, 20
print("point:", point)

# unpacking
x, y = point
print("x =", x)
print("y =", y)

# join two tuples
t1 = (1, 2, 3)
t2 = (4, 5)
t3 = t1 + t2
print("joined:", t3)

# repeat
print("repeated:", t1 * 2)

# tuples cannot be changed
# days[0] = "Sun"   # this gives TypeError

# to change, convert to list and back
temp = list(days)
temp[0] = "Sun"
days = tuple(temp)
print("after change:", days)

# sort gives a list
marks = (45, 78, 62, 90)
sorted_marks = sorted(marks)
print("sorted:", sorted_marks)