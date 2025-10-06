""" коллекции """
print("___пункт 1___")
list_check = [1,2,3,7,4,3]
list1 = [1,2,3,3,4]
list2 = [1,2,3,3,4,3]
list3 = [1,2,3,3,8,4]
list4 = [1,2,3,'3',8,4]

def checklist(list_int,check_list):
   for i in list_int:
      check_neok = ''
      count_list_int_i = list_int.count(i)
      count_check_list = check_list.count(i)
      if count_list_int_i != count_check_list:
         check_neok = 'X'
         break
   res = 'True' if check_neok == '' else 'False'
   print(res)      

checklist(list1,list_check)
checklist(list2,list_check)
checklist(list3,list_check)
checklist(list4,list_check)


print("___пункт 2___")
list_first = [1,2,3,4,3,6,7]
list_two = [7,6,3,5,3,2,1]
print("список 1:", list_first, "id:", id(list_first))
print("список 2:", list_two, "id:", id(list_two))
list = list_first.copy()
list_first[:] = list_two
list_two[:] = list
print("список 1:", list_first, "id:", id(list_first))
print("список 2:", list_two, "id:", id(list_two))

print("___пункт 3___")
matrix1 = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
matrix2 = ((2, 2, 2), (3, 3, 3), (4, 4, 4))
matrix = ()
matrix_res = ()
for i in range(3):
   for j in range(3):
      row = 0
      for k in range(3):
         row = row + matrix1[i][k] * matrix2[k][j]
      matrix_res = matrix_res + (row,)
   matrix = matrix + (matrix_res,)
   matrix_res = ()
for i in range(3):
   print(matrix[i])


   