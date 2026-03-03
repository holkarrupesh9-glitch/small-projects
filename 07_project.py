''' contact book system
what to build
Add contact (name, phone)
Search contact
delete contact
concepts used
Dictionary for contacts
Functions for contacts
Loop for repeated menu
strings for names and numbers'''
contact = {}
def add_contact(contacts):
    name = input("enter your name:")
    phone = int(input("enter your phone number:"))
    contacts[name] = phone

def search_contact(contacts):
    name = input("enter your name:")
    if name in contacts:
        print(contacts[name])
    else:
        print("contact not found")
    
def delete_contact(contacts):
    name = input("enter your name:")
    if name in contacts:
        contacts.pop(name)
    else: 
        print("contact not found")

while True:
    print("\n1.add")
    print("\n2.search")
    print("\n3.delete")
    print("\n4.exit")
    choose = int(input("Enter your choice(1-4):"))

    match choose:
        case 1:
            add_contact(contact)
        case 2:
            search_contact(contact)
        case 3:
            delete_contact(contact)
        case 4:
            print("you exit")
            break


