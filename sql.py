import re
import psycopg2
from datetime import datetime

# ===== PostgreSQL ulanish funksiyasi =====
def get_connection():
    return psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="Marat3107",
        host="localhost",
        port="5432"
    )

# ===== Kontaktlar va SMSlarni DBga yozish =====
def save_contact_to_db(name, phone):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO contacts (name, phone) VALUES (%s, %s)", (name, phone))
    conn.commit()
    cur.close()
    conn.close()

def save_sms_to_db(phone, message):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO sms (phone, message) VALUES (%s, %s)", (phone, message))
    conn.commit()
    cur.close()
    conn.close()

def load_contacts_from_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, phone FROM contacts")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def load_sms_from_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT phone, message, created_at FROM sms")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


# ======== Klasslar ========
class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.phone}"


class SMS:
    def __init__(self, phone, message, time=None):
        self.phone = phone
        self.message = message
        self.time = time if time else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def __str__(self):
        return f"[{self.time}] Xabar {self.phone} raqamiga: {self.message}"


class ContactManager:
    def add_contact(self):
        name = input("Ism kiriting: ")
        number_input = input("Telefon raqam kiriting: ")

        pattern = r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
        if re.match(pattern, number_input):
            save_contact_to_db(name, number_input)
            print(" Kontakt qo'shildi.\n")
        else:
            print(" Noto'g'ri raqam formati!\n")

    def view_contacts(self):
        rows = load_contacts_from_db()
        if not rows:
            print("Kontaktlar yo'q.\n")
        else:
            print(" Kontaktlar:")
            for row in rows:
                print(f"{row[0]} - {row[1]}")
            print()


class SMSManager:
    def send_sms(self):
        number_input = input("Telefon raqam kiriting: ")
        message = input("Xabar matnini kiriting: ")

        pattern = r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
        if re.match(pattern, number_input):
            save_sms_to_db(number_input, message)
            print(" Xabar yuborildi.\n")
        else:
            print(" Noto'g'ri raqam formati!\n")

    def view_sms(self):
        rows = load_sms_from_db()
        if not rows:
            print("Xabarlar yo'q.\n")
        else:
            print(" Xabarlar:")
            for row in rows:
                print(f"[{row[2]}] Xabar {row[0]} raqamiga: {row[1]}")
            print()


# ======== Menyu ========
def show_menu():
    print("\n=== Asosiy menyu ===")
    print("1. Kontaktlar bo'limi")
    print("2. SMS bo'limi")
    print("3. Chiqish\n")


def show_contact_menu():
    print("\n--- Kontakt Menejeri ---")
    print("1. Kontakt qo'shish")
    print("2. Kontaktlarni ko'rish")
    print("3. Orqaga\n")


def show_sms_menu():
    print("\n--- SMS Menejeri ---")
    print("1. Xabar yuborish")
    print("2. Xabarlarni ko'rish")
    print("3. Orqaga\n")


def run():
    contact_manager = ContactManager()
    sms_manager = SMSManager()

    while True:
        show_menu()
        choice = input("Tanlov kiriting (1-3): ")

        if choice == "1":
            while True:
                show_contact_menu()
                ch = input("Tanlov kiriting (1-3): ")
                if ch == "1":
                    contact_manager.add_contact()
                elif ch == "2":
                    contact_manager.view_contacts()
                elif ch == "3":
                    break
                else:
                    print(" Noto'g'ri tanlov.\n")

        elif choice == "2":
            while True:
                show_sms_menu()
                ch = input("Tanlov kiriting (1-3): ")
                if ch == "1":
                    sms_manager.send_sms()
                elif ch == "2":
                    sms_manager.view_sms()
                elif ch == "3":
                    break
                else:
                    print(" Noto'g'ri tanlov.\n")

        elif choice == "3":
            print(" Dasturdan chiqildi.")
            break
        else:
            print(" Noto'g'ri tanlov.\n")


run()
