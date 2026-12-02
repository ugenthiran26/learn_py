# dictionary practice

student = {"name": "Arun", "age": 21, "course": "MSc"}
print("student:", student)
print("type:", type(student))

# access
print("name:", student["name"])
print("age:", student.get("age"))
print("city:", student.get("city", "not found"))

# length
print("total keys:", len(student))

# check key
if "course" in student:
    print("course is there")

# add
student["city"] = "Coimbatore"
print("after add:", student)

# change
student["age"] = 22
print("after change:", student)

# update
student.update({"age": 23, "grade": "A"})
print("after update:", student)

# remove
student.pop("grade")
print("after pop:", student)

del student["city"]
print("after del:", student)

last = student.popitem()
print("popitem:", last)
print("now:", student)

# keys, values, items
marks = {"maths": 80, "python": 92, "sql": 75}
print("keys:", list(marks.keys()))
print("values:", list(marks.values()))
print("items:", list(marks.items()))

# loops
print("subjects:")
for subject in marks:
    print(subject)

for subject, mark in marks.items():
    print(subject, "->", mark)

# total and average
total = sum(marks.values())
avg = total / len(marks)
print("total =", total)
print("average =", avg)

# highest mark
best = max(marks, key=marks.get)
print("best subject:", best, marks[best])

# sorted by value
print("sorted by value:", dict(sorted(marks.items(), key=lambda x: x[1])))

# word count
text = "apple banana apple cherry banana apple"
count = {}
for word in text.split():
    if word in count:
        count[word] += 1
    else:
        count[word] = 1
print("word count:", count)

# nested dictionary
students = {
    "s1": {"name": "Arun", "mark": 85},
    "s2": {"name": "Priya", "mark": 91},
}
print("s2 name:", students["s2"]["name"])
for sid, info in students.items():
    print(sid, info["name"], info["mark"])

# two lists to dictionary
names = ["a", "b", "c"]
values = [1, 2, 3]
d = dict(zip(names, values))
print("from lists:", d)

# copy
copy1 = marks.copy()
copy1["maths"] = 100
print("original:", marks)
print("copy:", copy1)

# clear
copy1.clear()
print("after clear:", copy1)