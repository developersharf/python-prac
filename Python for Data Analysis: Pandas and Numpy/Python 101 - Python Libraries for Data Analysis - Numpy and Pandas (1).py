#!/usr/bin/env python
# coding: utf-8

# # TASK #1: DEFINE SINGLE AND MULTI-DIMENSIONAL  NUMPY ARRAYS

# In[1]:


# NumPy is a Linear Algebra Library used for multidimensional arrays
# NumPy brings the best of two worlds: (1) C/Fortran computational efficiency, (2) Python language easy syntax 
import numpy as np


# Let's define a one-dimensional array 
list_1 = [50, 60, 80, 100, 200, 300, 500, 600]
list_1


# In[2]:


# Let's create a numpy array from the list "my_list"
my_numpy_array = np.array(list_1)
my_numpy_array


# In[3]:


type(my_numpy_array)


# In[4]:


# Multi-dimensional (Matrix definition) 
my_matrix = np.array([[2, 5, 8], [7, 3, 6]])
my_matrix


# MINI CHALLENGE #1: 
# - Write a code that creates the following 2x4 numpy array
# 
# ```
# [[3 7 9 3] 
# [4 3 2 2]]
# ```

# In[5]:


our_matrix = np.array([[3, 7, 9, 3], [4, 3, 2, 2]])
our_matrix


# # TASK #2: LEVERAGE NUMPY BUILT-IN METHODS AND FUNCTIONS 

# In[6]:


# "rand()" uniform distribution between 0 and 1
x = np.random.rand(43)
x


# In[7]:


# you can create a matrix of random number as well
x = np.random.rand(3, 3)
x


# In[8]:


# "randint" is used to generate random integers between upper and lower bounds
x = np.random.randint(1, 50)
x


# In[9]:


# "randint" can be used to generate a certain number of random itegers as follows
x = np.random.randint(1, 100, 15)
x


# In[10]:


# np.arange creates an evenly spaced values within a given interval
x = np.arange(1, 50)
x


# In[11]:


# create a diagonal of ones and zeros everywhere else
x = np.eye(int(7))
x


# In[12]:


# Matrix of ones
x = np.ones((7, 7))
x


# In[13]:


# Array of zeros
x = np.zeros(7)
x


# MINI CHALLENGE #2:
# - Write a code that takes in a positive integer "x" from the user and creates a 1x10 array with random numbers ranging from 0 to "x"

# In[14]:


inp = int(input("enter a number: "))
x = np.random.randint(0, inp, 10)
x


# # TASK #3: PERFORM MATHEMATICAL OPERATIONS IN NUMPY

# In[75]:


# np.arange() returns an evenly spaced values within a given interval
x = np.arange(1, 10)
x


# In[16]:


y = np.arange(1, 10)
y


# In[17]:


# Add 2 numpy arrays together
sum = x + y
sum


# In[18]:


squared = x**2
squared


# In[19]:


sqrt = np.sqrt(squared)
sqrt


# In[20]:


z = np.exp(y)
z


# MINI CHALLENGE #3:
# - Given the X and Y values below, obtain the distance between them
# 
# ```
# X = [5, 7, 20]
# Y = [9, 15, 4]
# ```

# In[21]:


X = np.array([5, 7, 20])
Y = np.array([9, 15, 4])
z = np.sqrt(X**2 + Y**2)
distance = np.array(X) - np.array(Y)
distance
z


# # TASK #4: PERFORM ARRAYS SLICING AND INDEXING 

# In[22]:


my_numpy_array = np.array([3, 5, 6, 2, 8, 10, 20, 50])
my_numpy_array


# In[23]:


# Access specific index from the numpy array
my_numpy_array[-2]


# In[24]:


# Starting from the first index 0 up until and NOT including the last element
my_numpy_array[0:3]


# In[25]:


# Broadcasting, altering several values in a numpy array at once
my_numpy_array[0:4] = 5
my_numpy_array


# In[26]:


# Let's define a two dimensional nu0mpy array
matrix = np.random.randint(10, 20, (4,4))
matrix


# In[27]:


# Get a row from a mtrix
matrix[2]


# In[28]:


# Get one element
matrix[0][2]


# MINI CHALLENGE #4:
# - In the following matrix, replace the last row with 0
# 
# ```
# X = [2 30 20 -2 -4]
#     [3 4  40 -3 -2]
#     [-3 4 -6 90 10]
#     [25 45 34 22 12]
#     [13 24 22 32 37]
# ```
# 
# 

# In[29]:


X =np.array([[2, 30, 20, -2, -4],
    [3, 4,  40, -3, -2],
    [3, 4, -6, 90, 10],
    [25, 45, 34, 22, 12],
    [13, 24, 22, 32, 37]]
    )
X[-1] = 0
X


# # TASK #5: PERFORM ELEMENTS SELECTION (CONDITIONAL)

# In[30]:


matrix = np.random.randint(1, 10, (5, 5))
matrix


# In[31]:


new_matrix = matrix[matrix == 1]
new_matrix


# In[32]:


# Obtain odd elements only
new_matrix = matrix[matrix % 2 == 1]
new_matrix


# MINI CHALLENGE #5:
# - In the following matrix, replace negative elements by 0 and replace odd elements with -2
# 
# 
# ```
# X = [2 30 20 -2 -4]
#     [3 4  40 -3 -2]
#     [-3 4 -6 90 10]
#     [25 45 34 22 12]
#     [13 24 22 32 37]
# ```
# 

# In[33]:


X = np.array([[2, 30, 20, -2, -4],
    [3, 4, 40, -3, -2],
    [-3, 4, -6, 90, 10],
    [25, 45, 34, 22, 12],
    [13, 24, 22, 32, 37]])

X[X < 0] = 0
X[X % 2 == 1] = -2

X


# # TASK #6: UNDERSTAND PANDAS FUNDAMENTALS

# In[34]:


# Pandas is a data manipulation and analysis tool that is built on Numpy.
# Pandas uses a data structure known as DataFrame (think of it as Microsoft excel in Python). 
# DataFrames empower programmers to store and manipulate data in a tabular fashion (rows and columns).
# Series Vs. DataFrame? Series is considered a single column of a DataFrame.


# In[78]:


import pandas as pd


# In[36]:


# Let's define a two-dimensional Pandas DataFrame
# Note that you can create a pandas dataframe from a python dictionary
bank_client_df = pd.DataFrame({'Bank Client ID': [111, 222, 333],
                               'Bank Client Name': ["Ali", "Umar", "Uthman"],
                               'Net Worth [1000$]': [1411, 23022, 89333],
                               'Years with Bank': [1, 4, 9]})
bank_client_df


# In[37]:


# Let's obtain the data type 
type(bank_client_df)


# In[38]:


# you can only view the first couple of rows using .head()
bank_client_df.head(2)


# In[39]:


# you can only view the last couple of rows using .tail()
bank_client_df.tail(2)


# MINI CHALLENGE #6:
# - A porfolio contains a collection of securities such as stocks, bonds and ETFs. Define a dataframe named 'portfolio_df' that holds 3 different stock ticker symbols, number of shares, and price per share (feel free to choose any stocks)
# - Calculate the total value of the porfolio including all stocks

# In[84]:


portfolio_df = pd.DataFrame({'Stock Ticker Symbol':["AAPL", "AMZN", "T"],
                             'Price per Share[$]':[3500, 200, 40],
                             'Number of Stocks':[3, 4, 9]})

portfolio_df


# In[79]:


stocks_dollar_value = portfolio_df['Price per Share[$]']*portfolio_df['Number of Stocks']
stocks_dollar_value.sum()


# # TASK #7: PANDAS WITH CSV AND HTML DATA

# In[82]:


# Pandas is used to read a csv file and store data in a DataFrame
house_price_df = pd.read_html('https://www.livingin-canada.com/house-prices-canada.html')
house_price_df[0]


# In[ ]:





# In[43]:


# Read tabular data using read_html


# In[44]:


get_ipython().system('pip install lxml')


# In[45]:


get_ipython().system('python -m pip install --upgrade pip')


# MINI CHALLENGE #7:
# - Write a code that uses Pandas to read tabular US retirement data
# - You can use data from here: https://www.ssa.gov/oact/progdata/nra.html 

# In[83]:


retirement = pd.read_html('https://www.ssa.gov/oact/progdata/nra.html')
retirement[0]


# # TASK #8: PANDAS OPERATIONS

# In[85]:


# Let's define a dataframe as follows:
# Let's define a two-dimensional Pandas DataFrame
# Note that you can create a pandas dataframe from a python dictionary
bank_client_df = pd.DataFrame({'Bank Client ID': [111, 222, 333],
                               'Bank Client Name': ["Ali", "Umar", "Uthman"],
                               'Net Worth [1000$]': [1411, 23022, 89333],
                               'Years with Bank': [1, 4, 9]})
bank_client_df


# In[87]:


# Pick certain rows that satisfy a certain criteria 
df_loyal = bank_client_df[bank_client_df['Years with Bank'] >= 4]
df_loyal


# In[88]:


# Delete a column from a DataFrame
del bank_client_df['Bank Client ID']
bank_client_df


# MINI CHALLENGE #8:
# - Using "bank_client_df" DataFrame, leverage pandas operations to only select high networth individuals with minimum $5000 
# - What is the combined networth for all customers with 5000+ networth?

# In[91]:


# Pick certain rows that satisfy a certain criteria 
df_loyal = bank_client_df[bank_client_df['Net Worth [1000$]'] >= 5000]
df_loyal


# In[92]:


df_loyal['Net Worth [1000$]'].sum()


# # TASK #9: PANDAS WITH FUNCTIONS

# In[94]:


# Let's define a dataframe as follows:
bank_client_df = pd.DataFrame({'Bank client ID':[111, 222, 333, 444], 
                               'Bank Client Name':['Chanel', 'Steve', 'Mitch', 'Ryan'], 
                               'Net worth [$]':[3500, 29000, 10000, 2000], 
                               'Years with bank':[3, 4, 9, 5]})
bank_client_df


# In[96]:


# Define a function that increases all clients networth (stocks) by a fixed value of 20% (for simplicity sake) 
def networth_update(balance):
    return (balance*1.2)


# In[97]:


# You can apply a function to the DataFrame 
bank_client_df['Net worth [$]'].apply(networth_update)


# In[ ]:





# MINI CHALLENGE #9:
# - Define a function that triples the stock prices and adds $200
# - Apply the function to the DataFrame
# - Calculate the updated total networth of all clients combined

# In[98]:


def networth_update(balance):
    return ((balance*3) + 200)

bank_client_df['Net worth [$]'].apply(networth_update).sum()


# # TASK #10: PERFORM SORTING AND ORDERING IN PANDAS

# In[101]:


# Let's define a dataframe as follows:
bank_client_df = pd.DataFrame({'Bank client ID':[111, 222, 333, 444], 
                               'Bank Client Name':['Chanel', 'Steve', 'Mitch', 'Ryan'], 
                               'Net worth [$]':[3500, 29000, 10000, 2000], 
                               'Years with bank':[3, 4, 9, 5]})
bank_client_df


# In[105]:


# You can sort the values in the dataframe according to number of years with bank
bank_client_df.sort_values(by = "Years with bank")


# In[54]:


# Note that nothing changed in memory! you have to make sure that inplace is set to True


# In[106]:


# Set inplace = True to ensure that change has taken place in memory 
# You can sort the values in the dataframe according to number of years with bank
bank_client_df.sort_values(by = "Years with bank", inplace = True)


# In[107]:


# Note that now the change (ordering) took place 
# You can sort the values in the dataframe according to number of years with bank
bank_client_df


# # TASK #11: PERFORM CONCATENATING AND MERGING WITH PANDAS

# In[57]:


# Check this out: https://pandas.pydata.org/pandas-docs/stable/user_guide/merging.html


# In[109]:


df1 = pd.DataFrame({'A': ["A1", "A2", "A3", "A4"],
                    'B': ["B1", "B2", "B3", "B4"],
                    'C': ["C1", "C2", "C3", "C4"],
                    'D': ["D1", "D2", "D3", "D4"]},
                  index = [1, 2, 3, 4])


# In[110]:


df1


# In[119]:


df2 = pd.DataFrame({'A0': ["A5", "A6", "A7", "A8"],
                    'B0': ["B5", "B6", "B7", "B8"],
                    'C0': ["C5", "C6", "C7", "C8"],
                    'D0': ["D5", "D6", "D7", "D8"]},
                  index = [5, 6, 7, 8])


# In[120]:


df2


# In[121]:


result = pd.concat([df1, df2])


# In[122]:


result


# In[ ]:





# # TASK #12: PROJECT AND CONCLUDING REMARKS

# - Define a dataframe named 'Bank_df_1' that contains the first and last names for 5 bank clients with IDs = 1, 2, 3, 4, 5 
# - Assume that the bank got 5 new clients, define another dataframe named 'Bank_df_2' that contains a new clients with IDs = 6, 7, 8, 9, 10
# - Let's assume we obtained additional information (Annual Salary) about all our bank customers (10 customers) 
# - Concatenate both 'bank_df_1' and 'bank_df_2' dataframes
# - Merge client names and their newly added salary information using the 'Bank Client ID'
# - Let's assume that you became a new client to the bank
# - Define a new DataFrame that contains your information such as client ID (choose 11), first name, last name, and annual salary.
# - Add this new dataframe to the original dataframe 'bank_df_all'.

# In[ ]:





# # EXCELLENT JOB!

# # MINI CHALLENGES SOLUTIONS

# MINI CHALLENGE #1 SOLUTION: 
# - Write a code that creates the following 2x4 numpy array
# 
# ```
# [[3 7 9 3] 
# [4 3 2 2]]
# ```

# In[58]:


x = np.array([[[3, 7, 9, 3] , [4, 3, 2, 2]]])
x


# MINI CHALLENGE #2 SOLUTION:
# - Write a code that takes in a positive integer "x" from the user and creates a 1x10 array with random numbers ranging from 0 to "x"

# In[59]:


x = int(input("Please enter a positive integer value: "))
x = np.random.randint(1, x, 10)
x


# In[ ]:





# MINI CHALLENGE #3 SOLUTION:
# - Given the X and Y values below, obtain the distance between them
# 
# 
# ```
# X = [5, 7, 20]
# Y = [9, 15, 4]
# ```
# 
# 
# 

# In[60]:


X = np.array([5, 7, 20])
Y = np.array([9, 15, 4])
Z = np.sqrt(X**2 + Y**2)
Z


# MINI CHALLENGE #4 SOLUTION:
# - In the following matrix, replace the last row with 0
# 
# ```
# X = [2 30 20 -2 -4]
#     [3 4  40 -3 -2]
#     [-3 4 -6 90 10]
#     [25 45 34 22 12]
#     [13 24 22 32 37]
# ```
# 
# 
# 

# In[61]:


X = np.array([[2, 30, 20, -2, -4],
    [3, 4,  40, -3, -2],
    [-3, 4, -6, 90, 10],
    [25, 45, 34, 22, 12],
    [13, 24, 22, 32, 37]])


# In[62]:


X[4] = 0
X


# MINI CHALLENGE #5 SOLUTION:
# - In the following matrix, replace negative elements by 0 and replace odd elements with -2
# 
# 
# ```
# X = [2 30 20 -2 -4]
#     [3 4  40 -3 -2]
#     [-3 4 -6 90 10]
#     [25 45 34 22 12]
#     [13 24 22 32 37]
# ```

# In[63]:


X = np.array([[2, 30, 20, -2, -4],
    [3, 4,  40, -3, -2],
    [-3, 4, -6, 90, 10],
    [25, 45, 34, 22, 12],
    [13, 24, 22, 32, 37]])

X[X<0] = 0
X[X%2==1] = -2
X


# MINI CHALLENGE #6 SOLUTION:
# - A porfolio contains a collection of securities such as stocks, bonds and ETFs. Define a dataframe named 'portfolio_df' that holds 3 different stock ticker symbols, number of shares, and price per share (feel free to choose any stocks)
# - Calculate the total value of the porfolio including all stocks

# In[64]:


portfolio_df = pd.DataFrame({'stock ticker symbols':['AAPL', 'AMZN', 'T'],
                             'price per share [$]':[3500, 200, 40], 
                             'Number of stocks':[3, 4, 9]})
portfolio_df


# In[65]:


stocks_dollar_value = portfolio_df['price per share [$]'] * portfolio_df['Number of stocks']
print(stocks_dollar_value)
print('Total portfolio value = {}'.format(stocks_dollar_value.sum()))


# MINI CHALLENGE #7 SOLUTION:
# - Write a code that uses Pandas to read tabular US retirement data
# - You can use data from here: https://www.ssa.gov/oact/progdata/nra.html 

# In[66]:


# Read tabular data using read_html
retirement_age_df = pd.read_html('https://www.ssa.gov/oact/progdata/nra.html')
retirement_age_df


# MINI CHALLENGE #8 SOLUTION:
# - Using "bank_client_df" DataFrame, leverage pandas operations to only select high networth individuals with minimum $5000 
# - What is the combined networth for all customers with 5000+ networth?

# In[67]:


df_high_networth = bank_client_df[ (bank_client_df['Net worth [$]'] >= 5000) ]
df_high_networth


# In[68]:


df_high_networth['Net worth [$]'].sum()


# MINI CHALLENGE #9 SOLUTION:
# - Define a function that triples the stock prices and adds $200
# - Apply the function to the DataFrame
# - Calculate the updated total networth of all clients combined

# In[69]:


def networth_update(balance):
    return balance * 3 + 200 


# In[70]:


# You can apply a function to the DataFrame 
results = bank_client_df['Net worth [$]'].apply(networth_update)
results


# In[71]:


results.sum()


# PROJECT SOLUTION:

# In[72]:


# Creating a dataframe from a dictionary
# Let's define a dataframe with a list of bank clients with IDs = 1, 2, 3, 4, 5 

raw_data = {'Bank Client ID': ['1', '2', '3', '4', '5'],
            'First Name': ['Nancy', 'Alex', 'Shep', 'Max', 'Allen'], 
            'Last Name': ['Rob', 'Ali', 'George', 'Mitch', 'Steve']}

Bank_df_1 = pd.DataFrame(raw_data, columns = ['Bank Client ID', 'First Name', 'Last Name'])
Bank_df_1


# Let's define another dataframe for a separate list of clients (IDs = 6, 7, 8, 9, 10)
raw_data = {
        'Bank Client ID': ['6', '7', '8', '9', '10'],
        'First Name': ['Bill', 'Dina', 'Sarah', 'Heather', 'Holly'], 
        'Last Name': ['Christian', 'Mo', 'Steve', 'Bob', 'Michelle']}
Bank_df_2 = pd.DataFrame(raw_data, columns = ['Bank Client ID', 'First Name', 'Last Name'])
Bank_df_2


# Let's assume we obtained additional information (Annual Salary) about our bank customers 
# Note that data obtained is for all clients with IDs 1 to 10 
raw_data = {
        'Bank Client ID': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'],
        'Annual Salary [$/year]': [25000, 35000, 45000, 48000, 49000, 32000, 33000, 34000, 23000, 22000]}
bank_df_salary = pd.DataFrame(raw_data, columns = ['Bank Client ID','Annual Salary [$/year]'])
bank_df_salary


# Let's concatenate both dataframes #1 and #2
# Note that we now have client IDs from 1 to 10
bank_df_all = pd.concat([Bank_df_1, Bank_df_2])
bank_df_all


# Let's merge all data on 'Bank Client ID'
bank_df_all = pd.merge(bank_df_all, bank_df_salary, on = 'Bank Client ID')
bank_df_all


# In[73]:


new_client = {
        'Bank Client ID': ['11'],
        'First Name': ['Ry'], 
        'Last Name': ['Aly'],
        'Annual Salary [$/year]' : [1000]}
new_client_df = pd.DataFrame(new_client, columns = ['Bank Client ID', 'First Name', 'Last Name', 'Annual Salary [$/year]'])
new_client_df


# In[74]:


new_df = pd.concat([bank_df_all, new_client_df], axis = 0)
new_df

