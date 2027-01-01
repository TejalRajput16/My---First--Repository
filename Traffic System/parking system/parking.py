
# PARKING LOT MANAGEMENT SYSTEM

# Total parking capacity
total_slots = {
    "Bus": 5,
    "Car": 10,
    "Motorcycle": 15
}

# Currently parked vehicles
parked = {
    "Bus": [],
    "Car": [],
    "Motorcycle": []
}

# Parking charges per hour
rates = {
    "Bus": 50,
    "Car": 30,
    "Motorcycle": 10
}

while True:

    print("\n===== PARKING MANAGEMENT SYSTEM =====")
    print("1. Bus Parking")
    print("2. Car Parking")
    print("3. Motorcycle Parking")
    print("4. Remove Vehicle")
    print("5. Parking Status")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice in ["1", "2", "3"]:

        if choice == "1":
            vehicle = "Bus"
        elif choice == "2":
            vehicle = "Car"
        else:
            vehicle = "Motorcycle"

        if len(parked[vehicle]) < total_slots[vehicle]:

            number = input("Enter vehicle number: ")

            if any(number in v for group in parked.values()
                   for v in group):
                print("Vehicle already parked!")

            else:
                parked[vehicle].append(
                    [number, rates[vehicle]]
                )
                print(vehicle, "parked successfully!")

        else:
            print(vehicle, "Parking is FULL!")

    elif choice == "4":

        number = input("Enter vehicle number to remove: ")
        found = False

        for vehicle in parked:
            for v in parked[vehicle]:

                if v[0] == number:
                    parked[vehicle].remove(v)
                    print("Vehicle removed successfully!")
                    print("Parking charge per hour: Rs.", v[1])
                    found = True
                    break

            if found:
                break

        if not found:
            print("Vehicle not found!")

    elif choice == "5":

        print("\n===== PARKING STATUS =====")

        for vehicle in parked:
            occupied = len(parked[vehicle])
            available = total_slots[vehicle] - occupied

            print("\n", vehicle)
            print("Total Slots:", total_slots[vehicle])
            print("Occupied:", occupied)
            print("Available:", available)

    elif choice == "6":
        print("Thank you for using Parking Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
