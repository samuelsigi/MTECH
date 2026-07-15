import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin@123",   # Replace with your MySQL password
    database="sam"
)

cursor = conn.cursor()


def add_contact():
    fname = input("Enter Name: ")
    phno = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    sql = "INSERT INTO addressbook (fname, phno, email) VALUES (%s, %s, %s)"
    values = (fname, phno, email)

    cursor.execute(sql, values)
    conn.commit()

    print("Contact added successfully!")


def view_contacts():
    cursor.execute("SELECT * FROM addressbook")
    records = cursor.fetchall()

    if not records:
        print("Address book is empty.")
        return

    print("\nContacts:")
    for row in records:
        print(f"\nID: {row[0]}")
        print(f"Name: {row[1]}")
        print(f"Phone: {row[2]}")
        print(f"Email: {row[3]}")


def search_contact():
    fname = input("Enter name to search: ")

    sql = "SELECT * FROM addressbook WHERE fname=%s"
    cursor.execute(sql, (fname,))
    record = cursor.fetchone()

    if record:
        print("\nContact Found:")
        print(f"Name: {record[1]}")
        print(f"Phone: {record[2]}")
        print(f"Email: {record[3]}")
    else:
        print("Contact not found.")


def delete_contact():
    fname = input("Enter name to delete: ")

    sql = "DELETE FROM addressbook WHERE fname=%s"
    cursor.execute(sql, (fname,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")


while True:
    print("\n===== ADDRESS BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Exiting Address Book...")
        break
    else:
        print("Invalid choice! Please try again.")

cursor.close()
conn.close()