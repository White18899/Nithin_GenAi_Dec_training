marks = [78, 35, 92, 40, 61]
tup = tuple(marks)
print("List:", marks, "Type:", type(marks))
print("Tuple:", tup, "Type:", type(tup))
print("Highest mark:", max(marks))
print("Lowest mark:", min(marks))
passed = 0
# Count students who scored at least 40 marks
if marks[0] >= 40:
    passed += 1
if marks[1] >= 40:
    passed += 1
if marks[2] >= 40:
    passed += 1
if marks[3] >= 40:
    passed += 1
if marks[4] >= 40:
    passed += 1
print("Students scoring at least 40:", passed)
# Check if all marks are between 0 and 100
if min(marks) >= 0 and max(marks) <= 100:
    valid = True
else:
    valid = False
print("All marks valid 0 to 100", valid)
marks[0] = 85
print("Updated list:", marks)
