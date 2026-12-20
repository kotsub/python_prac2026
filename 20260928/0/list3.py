list1 = [67, 34, 3, 2, 5, 3434343, 3]

list2 = list1[len(list1) // 2 :]
list3 = list2[::2]
list4 = list3[::-1]
print(list4)
