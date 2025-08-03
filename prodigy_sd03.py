import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

CONTACTS_FILE = "contacts.json"

# Load existing contacts
def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            return json.load(file)
    return []

# Save contacts
def save_contacts():
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

# Add contact
def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    if name and phone and email:
        contacts.append({"name": name, "phone": phone, "email": email})
        save_contacts()
        refresh_list()
        clear_entries()
    else:
        messagebox.showwarning("Input Error", "Please fill all fields.")

# Edit contact
def edit_contact():
    selected = contact_listbox.curselection()
    if selected:
        index = selected[0]
        contact = contacts[index]
        new_name = simpledialog.askstring("Edit Name", "Enter new name:", initialvalue=contact["name"])
        new_phone = simpledialog.askstring("Edit Phone", "Enter new phone number:", initialvalue=contact["phone"])
        new_email = simpledialog.askstring("Edit Email", "Enter new email:", initialvalue=contact["email"])
        if new_name and new_phone and new_email:
            contacts[index] = {"name": new_name, "phone": new_phone, "email": new_email}
            save_contacts()
            refresh_list()
    else:
        messagebox.showinfo("Selection Error", "Select a contact to edit.")

# Delete contact
def delete_contact():
    selected = contact_listbox.curselection()
    if selected:
        index = selected[0]
        del contacts[index]
        save_contacts()
        refresh_list()
    else:
        messagebox.showinfo("Selection Error", "Select a contact to delete.")

# View contacts
def refresh_list():
    contact_listbox.delete(0, tk.END)
    for contact in contacts:
        contact_listbox.insert(tk.END, f"{contact['name']} | {contact['phone']} | {contact['email']}")

# Clear input fields
def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

# Main GUI
contacts = load_contacts()
root = tk.Tk()
root.title("Contact Management System")

# Input fields
tk.Label(root, text="Name").grid(row=0, column=0)
tk.Label(root, text="Phone").grid(row=1, column=0)
tk.Label(root, text="Email").grid(row=2, column=0)

name_entry = tk.Entry(root)
phone_entry = tk.Entry(root)
email_entry = tk.Entry(root)

name_entry.grid(row=0, column=1)
phone_entry.grid(row=1, column=1)
email_entry.grid(row=2, column=1)

# Buttons
tk.Button(root, text="Add Contact", command=add_contact).grid(row=3, column=0, columnspan=2, pady=5)
tk.Button(root, text="Edit Selected", command=edit_contact).grid(row=4, column=0, columnspan=2)
tk.Button(root, text="Delete Selected", command=delete_contact).grid(row=5, column=0, columnspan=2)

# Listbox
contact_listbox = tk.Listbox(root, width=50)
contact_listbox.grid(row=0, column=2, rowspan=6, padx=10)
refresh_list()

root.mainloop()
