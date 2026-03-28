print("  STUDENT MARKLIST  ")
m1=int(input("Enter subject 1 marks : "))
m2=int(input("Enter subject 2 marks : "))
m3=int(input("Enter subject 3 marks : "))
total=m1+m2+m3
print(f" Total Marks : {total}")
average=int(total/3)
print(f" Average : {average}")
if average>92 :
    print(" Grade : 'A+' ") 
    print("Outstanding Perfomance")
elif  average >=80:
    print(" Grade : 'A'") 
elif  average >=70:
    print(" Grade : 'B+'")   
elif  average >=60:
    print(" Grade : 'B'")   
elif  average >= 50:
    print(" Grade : 'C+' ") 
elif  average >=40 :
    print(" Grade : 'C'")        
else:
    print(" Grade : 'FAIL'")
    print(" you are fail in all subjects")     