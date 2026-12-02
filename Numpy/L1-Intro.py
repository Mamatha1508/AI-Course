import numpy as np

arr= np.array([10,20,30])
print(arr)

arr=arr+10
print(arr)

arr=arr-10
print(arr)

arr=arr*10
print(arr)

arr=arr/10
print(arr)

arr=arr//10
print(arr)

arr=arr%10
print(arr)

arr=arr**2
print(arr)


size=arr.size
print('size ',size)

shape= np.shape(arr)
print('shape ',shape)

dim= arr.ndim
print('dim ',dim)

dataType=  arr.dtype
print('dat type ',dataType)


arr_2D =np.array([[10,20,30],
         [40,50,60]])

print(arr_2D)

print('2d shape' , arr_2D.shape)
print('2d size' , arr_2D.size)
print('2d dim' , arr_2D.ndim)
print('2d data type' , arr_2D.dtype)



# Notes
#To create an array in numpy use np.array()
# size : Returns no.of elements in array 
# shape : Returns no.of rows and columns in the array
#         if the array is 1D then it returns the no.of elements as (element count ,)
# ndim : returns the no.of dimesions in the array
# dtype : returns the data type of elements
# An array contains same data type elements
