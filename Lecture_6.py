import pandas as pd
dct={
    'name':['Tom','Jerry','Krish','Jack'],
    'age':[20,21,22,23],
    'roll':[1,2,3,4]
}

df= pd.DataFrame(dct)
# print(df)
df
# display function print data with proper format
display(df)

df = pd.DataFrame(dct,index=['a','b','c','d'])
display(df)

# ------------------------------------------------------------------------------------

# gives the whole data of the file
df= pd.read_csv('student_data.csv')
#print (df)

# gives first 5 data of the data
df.head(5)
# gives the last 5 data of the data
df.tail(5)
# gives the size of the data in the terms of rows and columns
df.shape

# gives the meta data of the data i.e. data about the data
df.info()

# describes the data in briefly
# here 25% is q1, 50% is q2, 75% is q3 , here q is called Quartile
# q2 is median of the data , q1 is the median of starting to q2 ,q3 is the median from q2 to end of the data
df.describe()

# gives column
df.columns
# index
df.index

# ------------------------------------------------------------------------------------

# to excess the specific column of the data
df[['study_hours','internet_usage']]

# to excess the row of the data , this gives row in column format
df.iloc[0:5]

# to filter the data according to study_hours
df.loc[df['study_hours']==11]
# to filter the data according to study_hours , but it gives only two columns study_hours and sleep_hours
df.loc[df['study_hours']==11,['study_hours','sleep_hours']]

df.loc[df['study_hours']==11,['study_hours','sleep_hours']].iloc[4:8]

#
df2= df.loc[df['study_hours']==11]
df2[['study_hours','sleep_hours']]

df.loc[df['assignments_completed']==8].iloc[1]

# loc and iloc works on rows but to excess column we use this syntax
df[df['assignments_completed']>3]

# ------------------------------------------------------------------------------------

import pandas as pd

df=pd.read_csv("student_data.csv")
# This adds the new column to the data
df['age']= 20;

# column rename , this returns new dataframe
df = df.rename(columns ={'assignments_completed':'assign_completed'})
df
# This replace the coulmn with previous column in data
df = df.rename(columns ={'assignments_completed':'assign_completed'},inplace=True)
df
# Remove rows and columns
df.drop('assign_completed', axis=1)
display(df)

# ------------------------------------------------------------------------------------

dct1={
    'name': 'Vikash',
    'study':'Full',
    'lovelife':'None',
    'Bachhodi':'puri',
    'sleep':'kumbhkarn'

}
# Remove misisng value : removes NULL values
dct1.dropna()
display(dct1)


# Sort values by column
df.sort_values()







