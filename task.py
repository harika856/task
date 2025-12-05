import json
import os

CONTACT_FILE = "contacts.json"

# Load existing contacts (if file exists)
def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        return {}
    with open(CONTACT_FILE, "r") as f:
        return json.load(f)

# Save contacts to file
def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

# Add new contact
def add_contact(contacts, key, value):
    contacts[key] = value
    save_contacts(contacts)

# Update an existing contact
def update_contact(contacts, key, field, value):
    if key in contacts:
        contacts[key][field] = value
        save_contacts(contacts)
    else:
        print("Contact not found.")

# Delete contact
def delete_contact(contacts, key):
    if key in contacts:
        del contacts[key]
        save_contacts(contacts)
    else:
        print("Contact does not exist.")

# Search contact
def search_contact(contacts, key):
    return contacts.get(key, None)

def main_menu():
    contacts = load_contacts()

    while True:
        print("\n==== Contact Book ====")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Delete Contact")
        print("4. Search Contact")
        print("5. Show All Contacts")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            add_contact(contacts, name, {"phone": phone, "email": email})
            print("Contact added.")

        elif choice == "2":
            name = input("Enter name: ")
            field = input("Enter field to update (phone/email): ")
            value = input("Enter new value: ")
            update_contact(contacts, name, field, value)

        elif choice == "3":
            name = input("Enter name: ")
            delete_contact(contacts, name)

        elif choice == "4":
            name = input("Enter name: ")
            result = search_contact(contacts, name)
            if result:
                print("Found:", result)
            else:
                print("Contact not found.")

        elif choice == "5":
            print(json.dumps(contacts, indent=4))

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice! Try again.")

main_menu()