grades = [8,7,11,10,5]
index_grades = grades.index(11)
print("Index grades 11 ", index_grades)
grades.sort(reverse=True)
print("Sorted list ", grades)
#----------------------------------------------
numbers = [1,8,3]
numbers2 = numbers
numbers.append(5)
print(numbers)
print(numbers2)
#змінилися два списки тому що ми другому списку ніби додали перший список тобто ми просто створили другу назву одному і тому самому списку
numbers3 = numbers.copy()
numbers3.append(10)
print(numbers)
print(numbers3)