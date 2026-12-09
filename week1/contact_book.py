contacts = []

def add_contact(name,phone):
    details = {}
    phone = str(phone)
    if len(phone) == 10 and phone.isdigit():
        details["name"] = name.lower()
        details["phone"] = phone
        contacts.append(details)
        print(f"Contact {name} with phone number {phone} "
              "added successfully")
    else:
        print("Not a valid phone number")

def display_contacts():
    return contacts

def search_contact(name):
    name = name.lower()
    for contact in contacts:
        if contact["name"] == name:
            return contact
    return "Contact not found"

while True:
    print("Contact Book\nChoose the options below\n")
    print("1.Add a contact\n2.Display all the contacts\n"
          "3.Search a contact by name\nType 0 to quit")
    inp = int(input())
    if inp == 0:
        print("Exiting...")
        break
    elif inp == 1:
        try:
            name = input("Enter the name of the contact :")
            phno = input("Enter the phone number of the contact :")
            add_contact(name,phno)
        except Exception as e:
            print("Please enter correct details")

    elif inp == 2:
        if not contacts:
            print("No contacts to display")
        for con in contacts:
            print(f"Name: {con['name']}\nPhone Number: {con['phone']}")

    elif inp == 3:
        name = input("Enter the name of the contact :")
        result = search_contact(name)
        if result == "Contact not found":
            print(result)
        else:
            print(f"Name: {result['name']}\n"
                  f"Phone Number: {result['phone']}")
    else:
        print("PLease only choose valid option")
