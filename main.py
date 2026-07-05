phonebook={}
def add():
    name=input("enter the name :")
    phone=input("enter the phone number :")
    if name in phonebook:
        print("contaci allerdy existes")
    else:
        phonebook[name]=phone
        print("contact added successfully")
def delet():
    name=input("enter the name to delet :")
    if name in phonebook:
        del phonebook[name]
    else:
        print("contact not found")
def search():
    name=input("enter the name to seach")
    if name in phonebook:
        print(f"{name} : {phonebook[name]}")
    else:
        print("contact not found")
def update():
    name=input("enter the contact name to be updated :")
    if name in phonebook:
        newphone=input("enter the new phone number")
        phonebook[name]=newphone
        print("contact updated successfully")
    else:
        print("contact not found")
def view():
    if not phonebook:
        print("contact not found")
    else:
        print("\n--- Phone Book ---")
        for name,phone in phonebook.items():
            print(f"{name} : {phone}")

def main():
    while True:
        print("1. add contact")
        print("2. delet contact")
        print("3. search contact")
        print("4. update contact")
        print("5. view all contacts")
        print("6. exit")
        choice=input("enter your choice (1-6) :")
        if choice=="1":
            add()
        elif choice=="2":
            delet()
        elif choice=="3":
            search()
        elif choice=="4":
            update()
        elif choice=="5":
            view()
        elif choice=="6":
            break
        else:
            print("invalid choice")
main()