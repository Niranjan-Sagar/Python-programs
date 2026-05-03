# to implement data frame using list the cloumn names are 
# roll no. , stdent names, class, phone no., the data frame should consist of 5 rows



import pandas as pd
# create a two-dimensional list
datal = [['11', 'Omkar',5, 9579638450 ],
         ['10', 'Raj', 8, 6797135648],
         ['89', 'Manoj', 6, 7385023674 ],
         ['56', 'Arish', 10, 8697532159 ],
         ['23', 'Golya', 8, 9576134950 ]],


# create a DataFrame from the list
df = pd.DataFrame(datal,columns=['Roll no.', 'Student Name', 'Class', 'Phone no.'])
print(df)