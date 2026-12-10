contacts =[]


my_file = "file.txt"
def add_contacts(file):
        name = input("enter your name:")
        phone = int(input("enter your phone number:"))
        contacts.append({"name": name, "phone": phone})     
        print("contact added successfully")
        print(contacts)
        with open("file.txt", "a") as file:
            contants = file.write(f"{name},{phone}")
            add_contacts(file)
            return contacts
            
        
    
def search_contacts(file,search_name):
    return len(contacts) == 0
    
    
def show_contacts(file):
    with open(file, "r", encoding="utf-8") as f:
        data = f.read()
        return data
    
def read_contacts():
    with open("file.txt", "r", encoding= "utf-8") as f:
        contacts = f.read()
        return contacts
    
        
while True:
    choice = input("enter your chouce:")

    
    if choice == "4":
        print("read contacts")
        myFile = "file.txt"
        print(read_contacts())
        
    if choice == "1":
        print("Add contacts")

        with open("file.txt", "a") as file:
            add_contacts(file)
    elif choice == "2":
        print("show contacts")
        show_contacts()
    elif choice == "3":
        print("search contects")
        print(search_contacts(my_file))
        
    elif choice == "5":
        print("exit")
        break     
    else:
        print("invalid choice")
    

    
