# empty dictionary 
contacts = {}

while True:
    print('\nContact book')
    print('1. Create Contact')
    print('2. View Contact')
    print('3. Update Contact')
    print('4. Delete Contact')
    print('5. Search Contact')
    print('6. Count Contact')
    print('7. Exit')
    
    choice = input('Enter your choice = ')
    
    # 1. CREATE CONTACT
    if choice == '1':
        name = input('Enter your name = ')
        if name in contacts:
            print(f'Contact name {name} already exists!')
        else:
            age = input('Enter age = ')
            email = input('Enter email = ')
            mobile = input('Enter mobile number = ')
            contacts[name] = {'age': int(age), 'email': email, 'mobile': mobile}
            print('Contact has been created successfully.')
    
    # 2. VIEW CONTACT
    elif choice == '2':
        name = input('Enter contact name to view = ')
        if name in contacts:
            contact = contacts[name]
            print(f"Name: {name}, Age: {contact['age']}, Mobile: {contact['mobile']}, Email: {contact['email']}")
        else:
            print('Contact not found.')
    
    # 3. UPDATE CONTACT
    elif choice == '3':
        name = input('Enter name to update contact = ')
        if name in contacts:
            age = input('Enter updated age = ')
            email = input('Enter updated email = ')
            mobile = input('Enter updated mobile number = ')
            contacts[name] = {'age': int(age), 'email': email, 'mobile': mobile}
            print('Contact updated successfully.')
        else:
            print('Contact not found.')
    
    # 4. DELETE CONTACT
    elif choice == '4':
        name = input('Enter contact name to delete = ')
        if name in contacts:
            del contacts[name]
            print(f'Contact name {name} has been deleted successfully!')
        else:
            print('Contact not found.')
    
    # 5. SEARCH CONTACT
    elif choice == '5':
        search_name = input('Enter contact name to search = ')
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found - Name: {name}, Age: {contact['age']}, Mobile: {contact['mobile']}, Email: {contact['email']}")
                found = True
        if not found:
            print('No contact found.')
    
    # 6. COUNT CONTACTS
    elif choice == '6':
        print(f'Total contacts in your book: {len(contacts)}')
    
    # 7. EXIT
    elif choice == '7':
        print('Bye bye.....closing the program')
        break
    
    else:
        print('Invalid input')
