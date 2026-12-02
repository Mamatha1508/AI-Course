import numpy as np

arr= np.random.rand(6)
print(arr)

print(np.random.randint(1,100,size=6))

print(np.random.uniform(10,30,size=6))

np.random.seed(42)
print(np.random.randint(1,20,size=6))

print(np.random.choice(np.array(['A','B','C','D','E','F']),size=3))

arr1=np.array(['A','B','C','D','E','F'])
np.random.shuffle(arr1)
print(arr1)

# print(np.random.shuffle(np.array(['d','e','f'])))

print(np.random.normal(1,10))

# new way of doing seed operation meaning generating same rasom values for every run

rng= np.random.default_rng(42)

random_integers= rng.random(5)
print(random_integers)
print(rng.integers(1,10,size=5))
print(rng.choice(arr1,size=3))
print(rng.shuffle(arr1))




# Notes
# Random number generation, randint(), random(), seed() and generating sample datasets.
# rand : To generate random numbers from 0 to 1, it geenrates decimal numbers
#         ex : np.ramdom.rand()

# randint(start,end,size) : To generate random integers in a range of values with a size
#                       ex : np.random.randint(1,10,size=3)

# uniform(start,end,size) :  To generate random decimals in a range of values with a size
#                       ex : np.random.uniform(10,50,size=3)

# seed(value) : To geenrate same values every time while geenrating random values, this is helpful in ML for training model
#               ex: np.random.seed(42)
#               now we can generate as np.random.randint(1,5,size=3) and it always generates same numbers
# 
# New way of generating seed()
# default_rng(value):   ex:rng= np.random.default_rng(42)
#       rng.integers(1,10,size=3)
#       rng.choice()

# choice(array,size) : To return random values from the array of given size
#           ex: np.random.choice(np.array([1,2,3,4,5]),size=2) => o/p= 4,5 or even 4,4 as choice can repeat values
#           if we need unique values to be returned then np.random.choice(np.array([1,2,3,4,5]),size=2,replace=false)

# shuffle (array) : It shuffles the elements in original array 
#       ex: np.random.shuffle(arr)

