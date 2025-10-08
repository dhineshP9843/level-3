print("TAKSHASHILA UNIVERSITY")
print("ongur thidivanam")
print("----------------------")
print("student mark list")
print("----------------------")
m1=int(input("Enter the python mark"))
m2=int(input("Enter the DBMS mark "))
m3=int(input("Enter the accounce mark"))
Total=m1+m2+m3
print("Total mark:",Total)
if(m1>=40 and m2>=40 and m3>=40):
    print("Result:Pass")
else:
    print("Result:Fail")
if(Total>250):
    print("Grade o Grade")
elif(Total>200):
    print("Grade a+ Grade")
elif(Total>150):
    print("Grade a Grade")
else:
    print("Grade b Grade")
    
