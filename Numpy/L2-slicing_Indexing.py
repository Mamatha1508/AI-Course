import numpy as np

arr_1D= np.array([10,20,30])

print('accessing index value ',arr_1D[0])


print(arr_1D[0:2]) # startIndex(included) : stopIndex(excluded)

arr_2D=np.array([[10,20,30],[40,50,60]])

print(arr_2D[0:1,1:2]) # rowstartindex:rowstopindex , colstartIndex:colStopIndex

print(arr_2D[0:1,1]) # rowStartIndx:rowStopIndex, colnumberIndex

print(arr_2D[: , 2]) # allrows , 2nd column

print('arr ',arr_2D[2::-1, 3::-1])  # prints rows and columns in reverse order , so output is [[60,50,40],[30,20,10]]

arr_2D1= np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20],[21,22,23,24,25]])

print('step', arr_2D1[4::-2, 4::-2])

#Create a 2D NumPy array containing the marks of three students in three subjects. Then try to:
# 1. Print the marks of the second student.
# 2. Print the Maths marks of all three students.
# 3. Print the marks of the first two students.
# 4. Change the English marks of the third student to 100.

arr_practice=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(arr_practice[1])
# print(arr_practice[: , 0])
# print(arr_practice[0:2 ])
# arr_practice[1,0]=100
# print(arr_practice)



# Notes
# arr[index] : To access the value at the index
# arr[rowstart : rowend] : To select group of elements from row start to row end where start is included and row end excluded
# arr[:] : selects all rows
# arr[: 3] : selects from 0th index to index 2.
# arr[rowstart:rowend , colstart:colend]: To select group of elements from 2D array where row start and col start included and 
#                                         col end and row end excluded
# arr[: , :] : Selects all rows and cols
# arr[: , 0:3] : Selects all rows and 0-2 cols
# arr[ :2, :] : 0-1 rows and all cols
# arr[rowstart : rowend : step] : If we want to skip elements in btwn fro the row start to row end, step is given
#          arr=[1,2,3,4,5,6]      ex : arr[0:5 :2] -> [0,2,4] , it works like 1st is 0 index then 0+step =0+2=2 , 2+step=4 
#           these are indices
# arr[rowstart : rowend:step, colstart:colend:step ] : skips elemnts from rows and cols based on step
#               ex: arr[0:5:3, 0:5:2] => here rowstart=0 stopindex=5-1=4 step=3
#                                      first index =0 , 
#                                      next index = 0+step= 0+3=3 
#                                      next index= 3+3 =6 , which is out of array scope and hence it stops
#                   Similarly for column => first index=0 
#                                           next index= 0+step=0+2 = 2
#                                           next index= 2+step=2+2=4
#                                           next index= 4+step=4+2=6
# arr[rowstart:rowend:-step] : prints elements in reverse order , here row start > row end
#                           similar to above, row start, rowstart+step
#arr[rowstart : rowend:-step, colstart:colend:-step ] : prints elements in reverse order in both rows and cols
#            ex: arr[4::-2, 4::-2] => here rowstart=4 stopindex=0 as it is left empty  and step=-2
#                                      first index =4 , 
#                                      next index = 4+step= 4+(-2)=4-2=2 
#                                      next index= 2+(-2) =0 , 
#                                      next index= 0+(-2)=-2 which is out of array scope and hence it stops
#                   Similarly for column => first index=4 
#                                           next index= 4+step=4+(-2) = 2
#                                           next index= 2+step=2+(-2)=0
#                                           next index= 0+step=0+(-2)=-2
# Modifying elements : elements of array can be modified by accesing that value and change it to new value
#                       ex: arr[0,0]=100