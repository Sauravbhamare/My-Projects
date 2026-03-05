#main file for Admin login and customer login
from vehiclemanage import VehicleManage
from customermanage import CustomerManage

def login():
    while True:
        print("""
===== VEHICLE RENTAL SYSTEM =====
1. Admin Login
2. Customer Login
3. Customer Registration
4. Exit
""")
        ch = input("Enter choice: ")
        #admin login
        if ch == "1":
            uid = input("Enter Admin Username: ")
            pw = input("Enter Admin Password: ")
            if uid == "admin" and pw == "1234":
                print("\nAdmin Login Successful!")
                admin_menu()
            else:
                print("Invalid admin credentials.")
        #customer login
        elif ch == "2":
            user = CustomerManage.loginCustomer()
            if user:
                cid, cname = user
                customer_menu(cid, cname)
        #customer registration
        elif ch == "3":
            CustomerManage.registerCustomer()

        elif ch == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")
#admin menu
def admin_menu():
    while True:
        print("""
--- ADMIN MENU ---
1. Add Vehicle
2. Delete Vehicle
3. View All Vehicles
4. View All Customers
5. Delete Customer
6. Logout
""")
        ch = input("Enter choice: ")
        if ch == "1":
            VehicleManage.addVehicle()
        elif ch == "2":
            VehicleManage.delVehicle()
        elif ch == "3":
            VehicleManage.showallvehicles()
        elif ch == "4":
            CustomerManage.showAllCustomers()
        elif ch == "5":
            CustomerManage.delCustomer()
        elif ch == "6":
            print("Admin logged out.")
            break
        else:
            print("Invalid choice.")
#customer menu
def customer_menu(cid, cname):
    while True:
        print(f"""
--- CUSTOMER MENU ---
Welcome {cname} ({cid})
1. View Available Vehicles
2. Rent Vehicle
3. Return Vehicle
4. Logout
""")
        ch = input("Enter choice: ")
        if ch == "1":
            VehicleManage.showAvailableVehicles()
        elif ch == "2":
            VehicleManage.rentVehicle(cid, cname)
        elif ch == "3":
            VehicleManage.returnVehicle()
        elif ch == "4":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    login()
