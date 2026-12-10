
allow = []
parantel_consent:bool = False
# if age is less than 13 reject "you are too young not allowed"
# if age is greater than or equal to 13 and less than 18 and no parental consent reject
# if age is greater than or equat to 13 and less than 18 and have paretal consent accept
# if age greate than or equal to 18 and no cnic reject
# if age greate than or equal to 18 and  cnic accept
# if negative number or greater than 80 then "invalid input"

while True:
    def age():
        age = int(input("Enter your age "))
        global parantel_consent
        if age <  13:
            print("you are  too young ")
            
    def parent_reject():
        age = int(input("Enter your age"))
        
        if  age >= 13 and age <18:
            print("parental conset reject")
        else:
            print("parantal accept")
                
    
            
    def cnic():
        cnic = int(input("Eter your cnic"))
    
        if cnic == 0:
            print("your are allowed ")
            
        elif cnic != 0:
            print("not allowd ")
        elif cnic or age == 18:
            print("allowed") 
        else:
            print("invelid number")
   
    choice = int(input("Enter your choice"))
    
    if choice == 1:
        print(age())
        
    elif choice == 2:
        print(parent_reject())  
    elif choice == 3:
        print(cnic())  
        
    elif choice == 4:
        print()