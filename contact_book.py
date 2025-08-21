class Contact:
    """Class to represent a single contact."""

    def __init__(self, name: str, phone: str, email: str, address: str) -> None:
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def __str__(self) -> str:
        """String representation of a contact."""
        return (
            f"Name: {self.name}\n"
            f"Phone: {self.phone}\n"
            f"Email: {self.email}\n"
            f"Address: {self.address}"
        )

    def update(
        self,
        name: str | None = None,
        phone: str | None = None,
        email: str | None = None,
        address: str | None = None,
    ) -> None:
        """Updates contact details. Leaves fields unchanged when None or empty string."""
        if name:
            self.name = name
        if phone:
            self.phone = phone
        if email:
            self.email = email
        if address:
            self.address = address

class ContactManager:
    """Class to manage the collection of contacts."""

    def __init__(self) -> None:
        self.contacts: list[Contact] = []

    def add_contact(self) -> None:
        """Adds a new contact to the list."""
        print("\nEnter New Contact Details:")
        name = input("Name: ")
        phone = input("Phone Number: ")
        email = input("Email: ")
        address = input("Address: ")
        new_contact = Contact(name, phone, email, address)
        self.contacts.append(new_contact)
        print("\n✅ Contact added successfully!")

    def view_contacts(self) -> None:
        """Displays all saved contacts."""
        if not self.contacts:
            print("\nℹ No contacts found.")
            return
        print("\n--- Contact List ---")
        for i, contact in enumerate(self.contacts, 1):
            print(f"{i}. Name: {contact.name}, Phone: {contact.phone}")
        print("--------------------")

    def search_contact(self) -> list[Contact] | None:
        """Searches for a contact by name or phone number."""
        if not self.contacts:
            print("\nℹ No contacts to search.")
            return
            
        search_term = input("\nEnter name or phone number to search: ").lower()
        found_contacts = [
            contact for contact in self.contacts 
            if search_term in contact.name.lower() or search_term in contact.phone
        ]

        if not found_contacts:
            print("\n❌ No contact found with that search term.")
        else:
            print("\n--- Search Results ---")
            for contact in found_contacts:
                print(f"\n{contact}")
            print("----------------------")
        return found_contacts

    def update_contact(self) -> None:
        """Updates an existing contact's details."""
        print("\n--- Update Contact ---")
        results = self.search_contact()
        
        if not results:
            return

        if len(results) > 1:
            print("\nMultiple contacts found. Please be more specific.")
            return

    contact_to_update = results[0]
    print("\nEnter new details (leave blank to keep current value):")
        
    name = input(f"New Name ({contact_to_update.name}): ")
    phone = input(f"New Phone ({contact_to_update.phone}): ")
    email = input(f"New Email ({contact_to_update.email}): ")
    address = input(f"New Address ({contact_to_update.address}): ")

    contact_to_update.update(name, phone, email, address)
    print("\n✅ Contact updated successfully!")

    def delete_contact(self) -> None:
        """Deletes a contact."""
        print("\n--- Delete Contact ---")
        results = self.search_contact()

        if not results:
            return

        if len(results) > 1:
            print("\nMultiple contacts found. Please be more specific for deletion.")
            return
            
        contact_to_delete = results[0]
        confirm = input(f"\nAre you sure you want to delete {contact_to_delete.name}? (y/n): ").lower()
        
        if confirm == 'y':
            self.contacts.remove(contact_to_delete)
            print("\n✅ Contact deleted successfully!")
        else:
            print("\nDeletion cancelled.")

def main() -> None:
    """Main function to run the contact management application."""
    manager = ContactManager()

    while True:
        print("\n===== 📖 Contact Management System =====")
        print("1. Add New Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("=======================================")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            manager.add_contact()
        elif choice == '2':
            manager.view_contacts()
        elif choice == '3':
            manager.search_contact()
        elif choice == '4':
            manager.update_contact()
        elif choice == '5':
            manager.delete_contact()
        elif choice == '6':
            print("\n👋 Thank you for using the Contact Management System. Goodbye!")
            break
        else:
            print("\n⚠ Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()