list_sa=['a','b','c','d','e',20.3,30.2,5.2,5.8,8.5,12,15,17,19,21,23,25,27,29,31]
for value in list_sa:
 print(list_sa)                      #display list
 print(list_sa[5])                   #displays 5th index element
 list_sa.insert(5,'given-character') #replaces 5th index with given-character
 print(list_sa)                      #display list
 print(list_sa[7:10])                #display list from 7th to 10th index
 list_sa.extend([9,8,7,6,5])         #adds 5 integers into list
 print(list_sa)                      #display list
 del list_sa[7]                      #display index element of 7th index 
 list_sa.clear()                     #delete the entire list 