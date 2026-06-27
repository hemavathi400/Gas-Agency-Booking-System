
import tkinter as tk
from tkinter import messagebox
import mysql.connector
from datetime import date

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="gas_agency"
)

cursor = db.cursor()

root = tk.Tk()
root.title("Gas Agency Booking System")
root.geometry("500x500")

def add_customer():
    name = entry_name.get()
    phone = entry_phone.get()
    address = entry_address.get()
    connection = entry_connection.get()

    sql = "INSERT INTO customers (name, phone, address, connection_number) VALUES (%s,%s,%s,%s)"
    values = (name, phone, address, connection)

    try:
        cursor.execute(sql, values)
        db.commit()
        messagebox.showinfo("Success", "Customer Added Successfully")
    except:
        messagebox.showerror("Error", "Connection Number Already Exists")

def book_cylinder():
    connection = entry_connection.get()
    cursor.execute("SELECT customer_id FROM customers WHERE connection_number=%s", (connection,))
    result = cursor.fetchone()

    if result:
        customer_id = result[0]
        sql = "INSERT INTO bookings (customer_id, booking_date, status) VALUES (%s,%s,%s)"
        values = (customer_id, date.today(), "Booked")
        cursor.execute(sql, values)
        db.commit()
        messagebox.showinfo("Success", "Cylinder Booked Successfully")
    else:
        messagebox.showerror("Error", "Customer Not Found")

tk.Label(root, text="Customer Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Phone").pack()
entry_phone = tk.Entry(root)
entry_phone.pack()

tk.Label(root, text="Address").pack()
entry_address = tk.Entry(root)
entry_address.pack()

tk.Label(root, text="Connection Number").pack()
entry_connection = tk.Entry(root)
entry_connection.pack()

tk.Button(root, text="Add Customer", command=add_customer).pack(pady=10)
tk.Button(root, text="Book Cylinder", command=book_cylinder).pack(pady=10)

root.mainloop()
