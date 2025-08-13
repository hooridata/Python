def formated_name():
    print("If you want to quit enter q at any time.")
    while True:
        first_name = input("Enter your first name: ")
        if first_name.lower() == 'q':
            break
        last_name = input("Enter your last name: ")
        if last_name.lower() == 'q':
            break
        full_name = f"{first_name} {last_name}"
        print(full_name.title())

formated_name()