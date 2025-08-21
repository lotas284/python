from cryptography.fernet import Fernet
key = Fernet.generate_key()
cipher = Fernet(key)

def write_entry():
    entry = input("Write your diary entry: ")
    encrypted_entry = cipher.encrypt(entry.encode())

    with open("diary.txt", "ab") as file:

        file.write(encrypted_entry + b"\n")

        print("Entry saved securely!")

def read_entries():
    try:
        with open("diary.txt", "rb") as file:
            for line in file:
                decrypted_entry = cipher.decrypt(line.strip()).decode()
                print(decrypted_entry)
    except FileNotFoundError:
        print("No entries Yet")

while True:
    print("\n1. Write Entry")
    print("2. Read Entries")
    print("3. Exit")

    choice = input("Choose (1-3): ")

    if choice == "1":
        write_entry()
    elif choice == "2":
        read_entries()
    elif choice == "3":
        break 
    else:
        print("Invalid Choice!")

