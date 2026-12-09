days = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")
print(days)
print(days[0])  # Sunday
print(days[3]) # Wednesday
print(days[6]) # Saturday
print(len(days))
for day in days:
    print(day)
if "Monday" in days:
    print("Monday is in the tuple")
else:
    print("Monday is not in the tuple")
Colors = {"Red", "Blue", "Green", "Yellow"}
print(Colors)
Colors.add("Purple")
Colors.remove("Yellow")
input_color = input("Enter your favorite color: ")
favorite_color = input_color
Colors.add(favorite_color)
for color in Colors:
    print(color)
print(len(Colors))
Set1 = {1, 2, 3, 4, 5}
Set2 = {4, 5, 6, 7, 8}
union_set = Set1.union(Set2)
intersection_set = Set1.intersection(Set2)
diference_set = Set1.difference(Set2)