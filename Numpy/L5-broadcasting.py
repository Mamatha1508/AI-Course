import numpy as np

# Failed case
arr1= np.array([[1,2,3],[4,5,6]])
arr2=np.array([[1,2,3],[4,5,6],[7,8,9]])
#print(arr1+arr2) # fails


# passed usecases
# arr3.shape=(2,3) , arr4.shape=(2,3) => both matches
arr3= np.array([[1,2,3],[4,5,6]])
arr4=np.array([[1,2,3],[4,5,6]])
print(arr3+arr4)

# arr5.shape=(3,) , arr4.shape=(2,3) => col matches as we evaluate from ryt to left
arr5= np.array([1,2,3])
arr6=np.array([[1,2,3],[4,5,6]])
print(arr5+arr6)

# arr7.shape=(2,1) , arr8.shape=(2,3) => rows matches and arr7 column count is 1
arr7= np.array([[1],[2]])
arr8=np.array([[1,2,3],[4,5,6]])
print(arr7+arr8)

# Notes
# Broadcasting lets the arrays to perform mathematical operations btwn each other when the shapes are compatible
# It lets mathematical operations easily performed without manually writing loops
# ex: arr1.shape=(2,3) , arr2.shape=(3,3) , mathematical operations are not possible  as it is not satisfying the rules
# Rules : Both rows and column count of both arays should match or if row count matches then atleast one of the array's col count
# must be one and if col count matches then one of the row count must be 1