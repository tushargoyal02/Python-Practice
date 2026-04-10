# n=154
# temp=n
# total=0   #gullak
# while(n!=0):
#     rem=n%10                 # finding reminder here of n
#     n=n//10                  # diving the number n
#     total=total+rem*rem*rem    #rem**3      # getting the total of cube of reminder
#     print("values::", rem," -- n value:",n, "-- total:", total, "----temp--:", temp)


# if(total==temp):
#     print("Armstrong number:", temp)
# else:
#     print("Not Armstrong:", temp)










n=1634
countTemp=n
count=0
while(countTemp!=0):
    rem=countTemp%10
    countTemp=countTemp//10
    count=count+1

print(count, "--- n ---:",n)

temp=n
total=0   #gullak
while(n!=0):
    rem=n%10                 # finding reminder here of n
    n=n//10                  # diving the number n
    total=total+rem**count    #rem**3      # getting the total of cube of reminder
    print("values::", rem," -- n value:",n, "-- total:", total, "----temp--:", temp)


if(total==temp):
    print("Armstrong number:", temp)
else:
    print("Not Armstrong:", temp)

