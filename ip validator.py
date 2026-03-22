ip = input("Enter IP address: ")
parts = ip.split(".")

if len(parts) != 4:
    print("Invalid IP")
else:
    valid = True
    for part in parts:
        if not part.isdigit():
            valid = False
        else:
            num = int(part)
            if num < 0 or num > 255:
                valid = False

    if valid:
        print("Valid IP")
    else:
        print("Invalid IP")