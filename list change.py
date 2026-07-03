new_list = [9, 4, 8, 9, 7, 87, 'apple', 'man', 3.4]
#we can use some metod in list
new_list.pop(2)
new_list.pop(6)
#print(new_list)
#_______________
#print(len(new_list))
#print(type(new_list[6]))
#____________
#print(new_list.count(87))
new_list[0] = 87
#print(new_list.count(87))
#______________
new_list.reverse()
print(new_list)
#print(new_list.index(3.4))
#_______port1________
new_list2 =[]
for o in new_list :
    new_list2.append(o*2)
#print(new_list2)
#________port2_______
new_list3 =[o * 2 for o in new_list]
print(new_list3)
