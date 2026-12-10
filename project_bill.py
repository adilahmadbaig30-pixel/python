
customers = {}
while True:
    def add_customer():
       
        name  = input("add new cutomer")
        customer_id = input("Enter customer id ")
        customers[customer_id] = name
        print("customer add succesfully!:")
        print(customers)
    
    def  calculat_bill():
        units = int(input("Enter  electricity units "))
    
        if   units <= 100:
            rate = 10 

        elif units <= 200:
            rate = 15
        
        else:
            rate = 20 
        
        totale = units * rate
        print("total bill :", totale)
        
    def search_customer():
        customer_id = input("Enter customer ID: ")

        if customer_id in customers:
            print("Customer found!")
            print("Customer Name:", customers[customer_id])
        else:
            print("Customer not found!")
        
    def display_all_bill():
        return add_customer()
        
        
    def delete_customer():
        
        
        
    
            
        
        def main_menu():
            print("\n1. Add customer")
            print("2. Calculat bill")
            print("3. Search customer")
            print("4. Display all bill")
            print("5. Delete customer")
            print("6. Exit")
        main_menu()
    
    choice = int(input("Enter your choice"))
    
    if choice == 1:
        customer = input("Enter your name")
        add_customer()
        
    elif choice == 2:
        calculat_bill()
        
    elif choice == 3:
        search_customer()
        
    elif choice == 4:
        display_all_bill()
        
    elif choice == 5:
        delete_customer()
    elif choice == 6:
        break
        

    