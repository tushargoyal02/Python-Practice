num=12853
# haar ek digit mujhe chaiye [use % and divide]

maxi=0
while(num!=0):
    rem=num%10
    num=num//10
    if( rem> maxi):
        maxi=rem
    print("reminder:",rem,"--- Maximum::---", maxi)