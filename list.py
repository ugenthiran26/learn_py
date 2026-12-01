# list basics practice

marks = [45, 78, 62, 90, 33]
print("marks:", marks)

# access
print("first mark:", marks[0])
print("last mark:", marks[-1])

# add
marks.append(88)
print("after append:", marks)

marks.insert(2, 70)
print("after insert:", marks)

# remove
marks.remove(33)
print("after remove:", marks)

removed = marks.pop()
print("popped:", removed)
print("now:", marks)

# change a value
marks[0] = 50
print("changed first:", marks)

# loop
print("all marks:")
for m in marks:
    print(m)

# total and average
total = sum(marks)
avg = total / len(marks)
print("total =", total)
print("average =", avg)

# biggest and smallest
print("highest:", max(marks))
print("lowest:", min(marks))

# sort
marks.sort()
print("sorted:", marks)

# check pass marks (above 50)
passed = []
for m in marks:
    if m > 50:
        passed.append(m)
print("passed:", passed)