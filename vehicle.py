vehicle_type = input("Enter vehicle type: ").lower()
hours = float(input("Enter parking duration in hours: "))

if vehicle_type == "two-wheeler":
    fee = hours * 20
elif vehicle_type == "four-wheeler":
     fee = hours * 50
elif vehicle_type == "heavy vehicle":
    fee = hours * 100
else:
    fee = -1
    print("Invalid vehicle type")

if fee >= 0:
    print("Vehicle Type:", vehicle_type)
    print("Parking Duration:", hours)
    print("Total Parking Fee:", fee)
    