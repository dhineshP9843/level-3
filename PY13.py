print("jayaraj computer market")
print(" nejee street,podhuchary")
print("------------------------")
print("bill recipt")
print("------------------------")
n=input("Enter the iterm no")
name=input("Enter the partculars")
rate=int(input("Enter the rate"))
quty=int(input("Enter the qunt"))
Total=rate*quty
print("Total amount rupees",Total)
if(Total>=100000):
    Gst=Total*10
elif(Total>=50000):
    Gst=Total*5
elif(Total>=30000):
    Gst=Total*3
elif(Total>=10000):
    Gst=Total*1
else:
    Gst=Total*1
print("Gst",Gst)
amount=Total+Gst
print("amount to be paid",amount)
