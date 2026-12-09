fruits = ["cherry", "banana", "mango", "grapes", "apple"]
print(fruits)
print(fruits[0])
print(fruits[2])
print(fruits[4])
input_fruit = input("Enter your favorite fruit: ")
favorite_fruit = input_fruit.lower()
print(favorite_fruit)
fruits.append(favorite_fruit)
print(fruits)
fruits[1] = "mango"
fruits.remove("grapes")
print(len(fruits))
for fruit in fruits:
    print(fruit)
if "apple" in fruits:
    print("Apple is in the list!")
else: 
    print("Apple is not in the list.")
fruits.sort()
print(fruits)