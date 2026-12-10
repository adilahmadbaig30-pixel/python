with open ("file.te","w") as file:
    content = file.write("haw are you")
    file.close()
    
    
    with open ("file.text","w") as file:
        
        for i in range(5):
            name = input("Enter your name:")
            file.write(name + "\n")
           
            
students = ["adil", "ali", "ahmed", "bilal"]
with open ("file.fresh","w") as file:
    for name in students:
        file.write(name + "\n")
       

        