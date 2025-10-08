print("Goverment of Tamilnadu")
print("Electricity of board")
print("--------------------")
print("Bill Receipt")
print("--------------------")
eb=int(input("Enter the EB no"))
name=input("Enter the name")
pu=int(input("Enter the previous unit"))
cu=int(input("Enter the current unit"))
unit=cu-pu
print("unit consumed",unit) 
if(unit>=1000):
    amount=unit*100
    print("amount to be paid:",amount)
elif(unit>=500):
     amoutn=unit*5
     print("amount to be paid:",amount)
elif(unit>=100):
     amount=unit*2
     print("amount to be paid:",amount)
else:
     print("amount to be paid,nill")
