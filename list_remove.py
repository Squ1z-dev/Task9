fruits = ["banana", "apple", "mango", "orange", "banana"]
fruits.remove("banana")
print(fruits)
last_fruit = fruits.pop()
print(last_fruit, "Was deleted")
fruits.pop(0)
print(fruits)
fruits.clear()
print(fruits)