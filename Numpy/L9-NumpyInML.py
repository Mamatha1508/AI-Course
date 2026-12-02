import numpy as np

# Notes
# Numpy in Machine Learning
# numy is useful in machine learning as it helps to easily perform calculations on datset
# ex: consider hosue prediction model which has 4 cols ,serial no., size, bedroom count , price
# In ML, features are input values which are indicated by X and output is Label or Target represented by Y.
# rows with data as [[1,1000,2,45,00,000], [2,1500, 3, 50,00,000],[3,500,1,40,00,000]]
# Now we dont want column 1, then we can use slicing and suppose if we want to slect only few rows and cols then we can use slicing
# To calculate prediction errors(subtraction)= actual-predictions
# To find shape we can use np.shape()
# To add missing values with mean, we can use np.mean()
# To add missing values with median , we can use np.median()
# To find errors for linear regression for Loss function calculation  we can use np.square to square errors and then np.mean(np.sqaure)
# To find standanrd deviation np.std()
# To find standardization which is  z= (x-mean)/standard deviation
# what is standardization : It means for few algorithms such as KNN and SVM, we need feature scaling menaing need to get all the values
# to nearer mean values so that one column doesnt impact the prediction, to calculate that we use standardization and thhe dormula is
#            z= (x-mean)/standard deviation
# We calculate mean and standard deviation on training data only as if we calculate for test data the model might remember the results
# which it should not learn and can impact the result at live prediction which is known as data leakage