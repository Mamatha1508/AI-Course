import numpy as np

# reshape -> To convert 1D array to multi dimesnsional array like 2D array and returns new array and any changes to new array 
            # doesnt impact original array
# if -1 is given then numpy calculates the rows if -1 is given for rows and if -1 is given for cols, it calculates cols
# no.of elements must be equal to cols*rows
arr= np.array([10,20,30,40,50,60])

arr_reshaped=arr.reshape(2,3)
print(arr_reshaped)

arr_reshaped1= arr.reshape(3,-1)
print(arr_reshaped1)

arr_reshaped2= arr.reshape(-1,3)
print(arr_reshaped1)
print(arr)


# flatten => It flattens athe n-dimensional array to 1-d array and returns a new array, any changes to new array doesnt impact original one
arr_fl= np.array([[1,2,3],[4,5,6]])
arr_flatten= arr_fl.flatten()
print(arr_flatten)


#ravel() =>It flattens athe n-dimensional array to 1-d array and returnsa view meaning, any changes to new array impacts original one
arr_ravel= arr_fl.ravel()
print(arr_ravel)

arr_ravel[0]=0

print(arr_fl)     # original array element got updated as well as arr_ravel is flattened from arr_fl and both of them points to same location
print(arr_ravel)
print(arr_flatten)


# concatenate =>
arr_cc1= np.array([[10,20],[30,40]])
arr_cc2= np.array([[50,60],[70,80]]) 
arr_concatenate_row= np.concatenate((arr_cc1,arr_cc2))
print('concatenate' ,arr_concatenate_row)

print(arr_cc1.shape)
print(arr_cc2.shape)
arr_conactenate_Col= np.concatenate((arr_cc1,arr_cc2),axis=1)
print(arr_conactenate_Col)


#vstack() => similar to axis=0 adding rows
arr_v1=np.array([[10,20],[30,40]])
arr_v2= np.array([[50,60],[70,80]]) 

arr_vstack= np.vstack((arr_v1,arr_v2))
print(arr_vstack)

#hstack() => similar to axis=0 adding rows
arr_h1=np.array([[10,20],[30,40]])
arr_h2= np.array([[50,60],[70,80]]) 

arr_hstack= np.hstack((arr_h1,arr_h2))
print(arr_hstack)



# Write a Python program to:
# 1. Create a NumPy array containing numbers from 1 to 12.
# 2. Reshape it into 3 rows and 4 columns.
# 3. Convert the reshaped array into a 1D array using flatten().
# 4. Create another array containing [13, 14, 15, 16].
# 5. Join the two arrays using concatenate().


pract_array= np.array([1,2,3,4,5,6,7,8,9,10,11,12])
pract_reshaped= pract_array.reshape(3,4)
pract_flatten= pract_reshaped.flatten()

pract_array2= np.array([13,14,15,16])

pract_conc= np.concatenate((pract_flatten,pract_array2))

print(pract_conc)





#Notes
# reshape(), flatten(), ravel(), concatenate(), vstack() and hstack().

# reshape : changes the shape of array from 1D to 2D and vice versa and returns new array
#            ex: arr.reshape(2,3) ,arr.reshape(1,6)

# flatten : it converts 2D array to 1D array and returns new array and any changes to new array, doesnt change original array
#             ex: arr.flatten()

# ravel : It converts 2D array to1D array and returns a view when possible and returns a copy otherwise and changes made
#         to flattened array impacts original array as they both point to same array
#           ex: arr.ravel()

#concatenate : It concatenates 2 arrays into single array and returns new array
#           ex: newarr= np.concatenate((arr1,arr2),axis=0) or ex: newarr= np.concatenate((arr1,arr2),axis=1)
# axis=0 , it concatenates new array along the rows meaning the no.of rows increases
# axis=1 , it concatentaes new array along columns meaning no.of cols increases

# Rules to concatenate arrays
# 1. Either no.of rows or no.of cols must match
# 2. Either row count or col count of one of the array should be 1

#vstack : it concatenates two arrays and works similar to axis=0 where array gets concatenated along rows
# ex: np.vstack(arr1,arr2)

#hstack : it concatenates two arrays and works similar to axis=1 where array gets concatenated along cols
# ex: np.hstack(arr1,arr2)