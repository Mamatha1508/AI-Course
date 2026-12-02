import numpy as np

arr= np.array([1,2,3,4,5,6])

arr1= arr>=4
print(arr1)

arr2= arr[arr1]
print(arr2)

arr_2d= arr.reshape(2,3)
print(arr_2d>=3)

arr_2d_bool= arr_2d[arr_2d>=3]

print(arr_2d_bool)

arr_and= arr[(arr>2) & (arr<5)]
print(arr_and)

arr_or= arr[(arr>2)| (arr<5)]
print(arr_or)

arr_not= arr[~(arr<2)]
print(arr_not)

students = np.array([
    [101, 60, 70],
    [102, 45, 80],
    [103, 90, 85],
    [104, 35, 50],
    [105, 75, 95]
])

# cols are students , Maths,science

#select students whose Maths marks are greater than 60.
students_maths60 = students[students[:,1]>60]
print(students_maths60)

# where(condn, pass value, failed value)

students_pass= np.where((students[:,1]) & (students[:,2]>35), 'Pass', 'Fail')
print(students_pass)



#Notes
# when we add condiion to array, it eturns boolean array ex: [10,20,30] => arr>10 = [False,True,True]
# but if we want the elements that are >10 then we obtain it by arr[arr>10] this is boolean indexing where in arr[False,True,True],
#it checks for all the True values and returns them
# In this we can add slicing as well like select only few elements and add condition only on those
# ex: arr[arr[0:2 , 1:3]>10] => here it checks only 0 and 1 row and 1 and 2 cols and returns the values that are > 10

# np.where(condn,pass,fail ) : It is like where condn in sql which checks the condn and if it evaluates to true sets the pass value
#                               if failed,sets failed value 
#           arr=[[1,2,3],[4,5,6]]                   ex: np.where(arr[arr[0,0]==1] , 2, 0)