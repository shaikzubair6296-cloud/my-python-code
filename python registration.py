
import tkinter as tk
from tkinter import messagebox
import mysql.connector
import hashlib

# Connect to MySQL database
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="24386-cm-084",
        database="registration_db"
    )

# Register function
def register():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    password = password_entry.get()

    if not name or not email or not phone or not password:
        messagebox.showerror("Error", "Please fill all fields")
        return

    # Hash password before storing
    hashed_password = hashlib.sha256(
        password.encode()
    ).hexdigest()

    try:
        db = connect_db()
        cursor = db.cursor()

        query = """
        INSERT INTO users (name, email, phone, password)
        VALUES (%s, %s, %s, %s)
        """

        values = (name, email, phone, hashed_password)

        cursor.execute(query, values)
        db.commit()

        messagebox.showinfo(
            "Success", "Registration Successful!"
        )

        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)

        cursor.close()
        db.close()

    except mysql.connector.IntegrityError:
        messagebox.showerror("Error", "Email already registered")

    except mysql.connector.Error as e:
        messagebox.showerror("Database Error", str(e))


# Create GUI window
root = tk.Tk()
root.title("Registration Form")
root.geometry("400x450")
root.configure(bg="lightblue")

# Heading
heading = tk.Label(
    root,
    text="REGISTRATION FORM",
    font=("Arial", 18, "bold"),
    bg="lightblue"
)
heading.pack(pady=20)

# Name
tk.Label(root, text="Full Name", bg="lightblue").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=5)

# Email
tk.Label(root, text="Email", bg="lightblue").pack()
email_entry = tk.Entry(root, width=30)
email_entry.pack(pady=5)

# Phone
tk.Label(root, text="Phone Number", bg="lightblue").pack()
phone_entry = tk.Entry(root, width=30)
phone_entry.pack(pady=5)

# Password
tk.Label(root, text="Password", bg="lightblue").pack()
password_entry = tk.Entry(root, width=30, show="*")
password_entry.pack(pady=5)

# Register Button
register_button = tk.Button(
    root,
    text="REGISTER",
    command=register,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold"),
    width=15
)
register_button.pack(pady=25)

# Run application
root.mainloop()
