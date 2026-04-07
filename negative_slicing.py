# loops
# for loop , while loop
# is a looping statement used to perform a task on finite set of repeatation times
# for(int i=1; i<10;i++)       ( start; condition; increment/ decrement)
# for i  in   range(1,10)

n=18
count=0
for i in range(1,n+1):   #(1,12)
    if( n%i==0):
        count+=1
        print("Number are:", i, "Count::", count)

if(count==2):
    print("Prime number:",n)
else:
    print("not prime:",n)