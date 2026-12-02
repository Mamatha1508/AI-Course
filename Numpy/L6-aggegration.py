import numpy as np

arr= np.array([10,20,30])

print(np.sum(arr))
print(np.min(arr))
print(np.max(arr))
print(np.mean(arr))
print(np.median(arr))
print(np.std(arr))
print(np.var(arr))


arr1=np.array([[10,20,30],[40,50,60]])
print(np.sum(arr1,axis=0))
print(np.sum(arr1,axis=1))

print(np.min(arr1,axis=0))
print(np.min(arr1,axis=1))

print(np.max(arr1,axis=0))
print(np.max(arr1,axis=1))

print(np.mean(arr1,axis=0))
print(np.mean(arr1,axis=1))

print(np.median(arr1,axis=0))
print(np.median(arr1,axis=1))

print(np.std(arr1,axis=0))
print(np.std(arr1,axis=1))

print(np.var(arr1,axis=0))
print(np.var(arr1,axis=1))


print(np.argmin(arr1))
print(np.argmax(arr1))
print(np.cumsum(arr1))

print(np.percentile(arr1,50))


# Notes
# sum(), mean(), min(), max(), std(), var(), argmax() and argmin().

# sum : calculates sum of elements and returns the sum
#       ex: np.sum(arr)

# mean : calculates average of the elements in the array
#       ex: np.mean(arr,axis=0) , np.mean(arr,axis=1)
#       axis=0 calcualtes mean of the individual cols of all the rows to make a single row
#       axis=1 calculates mean of the individual rows of all cols to make a single column

# min : calculates the min value in the array
#       ex: np.min(arr)

# std : calculates the standard deviation  meaning how far are the eleemnts from the mean
#       ex: np.std(arr)

# var : calculates the variance of the array meaning it also calculates how far the elements are from the mean, 
#       variance= square of standard deviation
#       ex : np.var(arr)

# argmax : returns the index of max value of the array
#           ex : np.argmax(arr)

# argmin : returns the index of min value of the array
#           ex: np.argmin(arr)

# Note : For 2D array axis=0 and axis=1 is applicable for all the above methods
# To remember easily axis=0=vstack= increases no.of columns and if mean or any methos is applied it calculates along the
# rows to minimize the no.of rows to 1
#similarly axis=1=hstack= increases no.of columns and if mean or any method is applied it calculates along the
# cols to minimize the no.of cols to 1

