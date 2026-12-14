# a1 = int(input("Enter number 1 :"))
# a2 = int(input("Enter number 2 :"))
# a3 = int(input("Enter number 3 :"))
# a4 = int(input("Enter number 4 :"))


# if(a1 > a2 and a1>a3 and a1>a4):
#     print("Greats Number is a1 :" , a1)

# elif(a2 > a1 and a2>a3 and a2>a4):
#     print("Greats Number is a2 :" , a2)    

# elif(a3 > a1 and a3>a2 and a3>a4):
#     print("Greats Number is a3 :" , a3)     

# elif(a4 > a1 and a4>a2 and a4>a3):
#     print("Greats Number is a4 :" , a4)        




# result finder

marks1 = int(input("Enter marks 1 :"))
marks2 = int(input("Enter marks 2 :"))
marks3 = int(input("Enter marks 3 :"))

#check for  total percentage

total_percentage = (100 * (marks1 +marks2 + marks3))/300

if(total_percentage >=40 and marks1>=33 and marks2>=33 and marks3>=33):
   print(f"You are passed: {total_percentage:.2f}%")

else:
    print(f"You are failed , {total_percentage:.2f}%")