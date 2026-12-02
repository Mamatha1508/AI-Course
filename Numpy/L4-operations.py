import numpy as np

arr= np.array([10,20,30])

arr=arr+5
print(arr)
arr=arr-5
arr=arr*5
arr=arr/5
arr=arr//5
arr=arr%5
arr=arr**2
print(arr)

arr1= np.array([1,2,3])
arr2= np.array([4,5,6])

#mathematical operations
print(arr1+arr2)
print(arr1-arr2)
print(arr1*arr2)
print(arr1//arr2)
print(arr1%arr2)
print(arr1**arr2)

# comparision operations
print(arr1>3)
print(arr1<3)
print(arr1==3)
print(arr1>=3)
print(arr1<=3)
print(arr1!=3)

# functions

print(np.square(arr1))
print(np.sqrt(arr1))
print(np.abs(np.array([-1,-2,-4])))
print(np.sum(arr1))
print(np.mean(arr1))
print(np.median(arr2))
print(np.round((np.array([10.123,12.678,34.890])),1))

# Use NumPy to complete these tasks:
# 1. Create an array containing [10, 20, 30, 40, 50].
# 2. Add 10 to every element.
# 3. Multiply every element by 3.
# 4. Subtract [1, 2, 3, 4, 5] from the original array.
# 5. Square every element of the original array.
# 6. Identify which elements are greater than 25.
# 7. Calculate the square root of [25, 36, 49, 64].
# 8. Create actual prices [40, 50, 60, 70] and predicted prices [35, 55, 58, 65]. Calculate the errors and MSE.

pract_array= np.array([10,20,30,40,50])
pract_add=pract_array+10
pract_mul=pract_array*3
pract_array3=pract_array-np.array([1,2,3,4,5])
pract_sq= pract_array**2
pract_bool= pract_sq>25
pract_root= np.sqrt(np.array([25,36,49,64]))
actual_prices=np.array([40, 50, 60, 70])
predicted_prices= np.array([35,55,58,65])

error= predicted_prices-actual_prices
mse= np.mean(error**2)

print(pract_add)
print(pract_mul)
print(pract_array3)
print(pract_sq)
print(pract_bool)
print(pract_root)
print(error)
print(mse)



# Notes 
# Addition, subtraction, multiplication, division, powers, comparisons and vectorized calculations.
# Addition : to sum each element of array with single value or another array
#           ex: arr+5 , adds 5 to each element of array
#               arr1+arr2 , if the shapes are compatible then corresponding elemnts are added
#           ex: [[1,2,3],[4,5,6]]+[7,8,9]= [7,8,9] is added to both the rows respective elemnts
# For subtraction, multiplication, division, power, modulus works the same way
# sum : performs sum of each element in the array and returns sum
# mean : calculates average of all the elemnts in the array
# median : calculates median of the eleemnts in the array
# sqrt : calculates square root of each element
# square : calculates square of each element
# abs : converts all the elements to positive values and retrns new array
# min : returns min value in the array
# max : returns max value in the array
