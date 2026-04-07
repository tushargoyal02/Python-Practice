
# string 
data='REGEX'
size=len(data)      #total character
newstr=""


for i in range(0,size): #(0,9)
    #if( data[i] =='A' or data[i] =='E' or data[i] =='I' or data[i] =='O' or data[i] =='U')

    if( data[i] not in 'AEIOU'):
        newstr=newstr+data[i]

print(newstr)

