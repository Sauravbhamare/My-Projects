from prettytable import PrettyTable
from car import Car
from bike import Bike
from truck import Truck

#file for vehicle management operations
class VehicleManage:
    #add vehicle
    @staticmethod
    def addVehicle():
        vid = input("Enter Vehicle ID: ")
        brand = input("Enter Vehicle Brand: ")
        color = input("Enter Vehicle Color: ")
        price_per_day = input("Enter Rent Per Day: ")

        print('''Select vehicle type:
            \n1. Car\n2. Bike\n3. Truck''')
        ch = input("Enter Choice: ")

        if ch == "1":
            v = Car(vid, brand, color, price_per_day, "Available")
        elif ch == "2":
            v = Bike(vid, brand, color, price_per_day, "Available")
        elif ch == "3":
            v = Truck(vid, brand, color, price_per_day, "Available")
        else:
            print("Invalid choice.")
            return

        with open("vehicle_data.txt", "a") as fp:
            fp.write(str(v) + "\n")

        print("Vehicle Added Successfully.")
    #showallvehicles
    @staticmethod
    def showallvehicles():
        try:
            with open("vehicle_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            print("No vehicles found.")
            return

        if not lines:
            print("No vehicles found.")
            return

        table = PrettyTable()
        table.field_names = [
            "ID", "Brand", "Type", "Color", "Price/Day", "Status",
            "Customer ID", "Customer Name", "Days", "Total Cost"
        ]

        for line in lines:
            rec = line.strip().split(",")

            
            vid = rec[0].split(":")[1]
            brand = rec[1].split(":")[1]
            vtype = rec[2].split(":")[1]
            color = rec[3].split(":")[1]
            price = rec[4].split(":")[1]
            status = rec[5].split(":")[1]

            # default blank rental details
            cust_id = "-"
            cust_name = "-"
            days = "-"
            total = "-"

            # rented then  extracting extra fields
            if status == "Rented" and len(rec) >= 10:
                cust_id = rec[6].split(":")[1]
                cust_name = rec[7].split(":")[1]
                days = rec[8].split(":")[1]
                total = rec[9].split(":")[1]

            table.add_row([
                vid, brand, vtype, color, price, status,
                cust_id, cust_name, days, total
            ])

        print("\n--- Vehicles ---")
        print(table)

    #Delete a vehicle
    @staticmethod
    def delVehicle():
        vid = input("Enter Vehicle ID to delete: ")

        try:
            with open("vehicle_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            print("No vehicle records.")
            return

        new_lines = []
        deleted = False
        for line in lines:
            if not line.startswith("ID:" + vid + ","):
                new_lines.append(line)
            else:
                deleted = True

        if not deleted:
            print("Vehicle ID not found.")
            return

        with open("vehicle_data.txt", "w") as fp:
            fp.writelines(new_lines)

        print("Vehicle Deleted Successfully.")
    #Customer menu
    #Show available vehicle
    @staticmethod
    def showAvailableVehicles():
        vtype = input("Enter Vehicle type (Car/Bike/Truck): ")

        try:
            with open("vehicle_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            print("No vehicles found.")
            return

        table = PrettyTable()
        table.field_names = ["ID", "Brand", "Type", "Color", "Price/Day"]

        count = 0
        for line in lines:
            if f"TYPE:{vtype}" in line and "STATUS:Available" in line:
                rec = line.strip().split(",")
                vid = rec[0].split(":")[1]
                brand = rec[1].split(":")[1]
                vtype_r = rec[2].split(":")[1]
                color = rec[3].split(":")[1]
                price = rec[4].split(":")[1]
                table.add_row([vid, brand, vtype_r, color, price])
                count += 1

        if count == 0:
            print(f"No available {vtype} vehicles.")
        else:
            print(f"\n--- Available {vtype}s ---")
            print(table)
    #rent a vehicle
    @staticmethod
    def rentVehicle(cid, cname):
        vid = input("Enter Vehicle ID to rent: ")

        try:
            with open("vehicle_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            print("No vehicle records.")
            return

        new_lines = []
        found = False
        for line in lines:
            rec = line.strip().split(",")
            if rec[0] == "ID:" + vid:
                found = True
                status_field = rec[5] if len(rec) > 5 else "STATUS:Available"
                status_val = status_field.split(":")[1] if ":" in status_field else status_field

                if status_val == "Rented":
                    print("Vehicle already rented.")
                    new_lines.append(line)
                else:
                    # Rent it
                    try:
                        days = int(input("Enter number of days: "))
                    except ValueError:
                        print("Invalid number of days.")
                        new_lines.append(line)
                        continue

                    price = float(rec[4].split(":")[1])
                    total = price * days

                    # Build updated record: keep base 6 fields then append rental info
                    base = rec[:6]
                    base[5] = "STATUS:Rented"
                    rental_info = [
                        f"CUSTOMER_ID:{cid}",
                        f"CUSTOMER_NAME:{cname}",
                        f"DAYS:{days}",
                        f"TOTAL:{total}"
                    ]
                    updated = ",".join(base + rental_info)
                    new_lines.append(updated + "\n")
                    print(f"Vehicle rented successfully. Total cost = {total}")
            else:
                new_lines.append(line)

        if not found:
            print("Vehicle ID not found.")
            return

        with open("vehicle_data.txt", "w") as fp:
            fp.writelines(new_lines)
    #return vehicle
    @staticmethod
    def returnVehicle():
        vid = input("Enter Vehicle ID to return: ")

        try:
            with open("vehicle_data.txt", "r") as fp:
                lines = [l for l in fp.readlines() if l.strip()]
        except FileNotFoundError:
            print("No vehicle records.")
            return

        new_lines = []
        returned = False

        for line in lines:
            rec = line.strip().split(",")
            if rec[0] == "ID:" + vid:
                # if already available (STATUS:Available) — nothing to do
                status_field = rec[5] if len(rec) > 5 else "STATUS:Available"
                status_val = status_field.split(":")[1] if ":" in status_field else status_field

                if status_val == "Available":
                    print("Vehicle already available.")
                    new_lines.append(line)
                else:
                    base = rec[:6]
                    base[5] = "STATUS:Available"
                    new_lines.append(",".join(base) + "\n")
                    print("Vehicle returned successfully.")
                    returned = True
            else:
                new_lines.append(line)

        if not returned:
            found_any = any(l.startswith("ID:" + vid + ",") for l in lines)
            if not found_any:
                print("Vehicle ID not found.")
                return

        with open("vehicle_data.txt", "w") as fp:
            fp.writelines(new_lines)
