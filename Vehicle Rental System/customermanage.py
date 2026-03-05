from customer import Customer
from prettytable import PrettyTable
#customer related operations
class CustomerManage:
    #generate customer id
    @staticmethod
    def _generateCustomerID():
        # autogenerate like CUST100, CUST101 ...
        try:
            with open("customer_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            return "CUST100"

        if not lines:
            return "CUST100"

        last = lines[-1].strip().split(",")[0]  # e.g. CUSTOMER_ID:CUST100
        last_num = int(last.split(":")[1].replace("CUST", ""))
        return f"CUST{last_num + 1}"
    #register customer
    @staticmethod
    def registerCustomer():
        print("\n--- Customer Registration ---")
        cid = CustomerManage._generateCustomerID()
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        password = input("Create Password: ")

        c = Customer(cid, name, phone, email, password)

        with open("customer_data.txt", "a") as fp:
            fp.write(str(c) + "\n")

        print(f"\nRegistration Successful! Your Customer ID: {cid}\n")
    #login customer
    @staticmethod
    def loginCustomer():
        print("\n--- Customer Login ---")
        cid = input("Enter Customer ID: ")
        password = input("Enter Password: ")

        try:
            with open("customer_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            print("No customer records found.")
            return None

        for line in lines:
            rec = line.strip().split(",")
            stored_id = rec[0].split(":")[1]
            stored_name = rec[1].split(":")[1]
            stored_pass = rec[4].split(":")[1]

            if cid == stored_id and password == stored_pass:
                print(f"\nWelcome {stored_name}!\n")
                return stored_id, stored_name

        print("Invalid Customer ID or Password.")
        return None
    #view all customers to admin
    @staticmethod
    def showAllCustomers():
        try:
            with open("customer_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            print("No customer records found.")
            return

        if not lines:
            print("No customers found.")
            return

        table = PrettyTable()
        table.field_names = ["Customer ID", "Name", "Phone", "Email"]

        for line in lines:
            rec = line.strip().split(",")
            cid = rec[0].split(":")[1]
            name = rec[1].split(":")[1]
            phone = rec[2].split(":")[1]
            email = rec[3].split(":")[1]
            table.add_row([cid, name, phone, email])

        print("\n--- Customers ---")
        print(table)
    #Delete a customer
    @staticmethod
    def delCustomer():
        cid = input("Enter Customer ID to delete: ")

        try:
            with open("customer_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            print("No customer records found.")
            return

        new_lines = []
        deleted = False
        for line in lines:
            if not line.startswith("CUSTOMER_ID:" + cid + ","):
                new_lines.append(line)
            else:
                deleted = True

        if not deleted:
            print("Customer ID not found.")
            return

        with open("customer_data.txt", "w") as fp:
            fp.writelines(new_lines)

        print("Customer Deleted Successfully.")
