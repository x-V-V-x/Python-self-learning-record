months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

id = int(input("Enter the number of month: "))

if 1 <= id <= 12:
    print(months[id - 1])
else:
    print("Invalid month")
