list1 = []
for i in range(1,4):
    list1.append(input("Enter product: "))
list1.insert(1,"parsley")
list2 = ["beet", "carrot"]
list1.extend(list2)#якщо тут використати append то в нас получиться список в списку а так в нас получається що ми додаємо окремо елементи
print(list1)