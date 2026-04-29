import tkinter as tk
from tkinter import ttk, messagebox
import database

class MembersFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8FAFC")
        self.controller = controller
        
        tk.Label(self, text="👤 Member Registration", font=("Helvetica", 18, "bold"), bg="#F8FAFC", fg="#0F172A").pack(pady=10)
        
        form_frame = tk.Frame(self, bg="#F8FAFC")
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Name:", bg="#F8FAFC").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_name = tk.Entry(form_frame, width=30)
        self.entry_name.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Contact:", bg="#F8FAFC").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_contact = tk.Entry(form_frame, width=30)
        self.entry_contact.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Address:", bg="#F8FAFC").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.entry_address = tk.Entry(form_frame, width=30)
        self.entry_address.grid(row=2, column=1, padx=5, pady=5)
        
        btn_frame = tk.Frame(self, bg="#F8FAFC")
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Register", bg="#4CAF50", fg="white", width=15, command=self.register_member).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Update", bg="#FF9800", fg="white", width=15, command=self.update_member).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Delete", bg="#F44336", fg="white", width=15, command=self.delete_member).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Clear", bg="#9E9E9E", fg="white", width=10, command=self.clear_fields).grid(row=0, column=3, padx=5)
        
        columns = ("ID", "Name", "Contact", "Address")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(pady=10, fill="x", padx=20)
        self.tree.bind("<ButtonRelease-1>", self.get_selected_row)
        
        tk.Button(self, text="Back to Dashboard", bg="#90CAF9", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)
        
        self.load_data()
        
    def on_show(self):
        self.load_data()
        
    def clear_fields(self):
        self.entry_name.delete(0, tk.END)
        self.entry_contact.delete(0, tk.END)
        self.entry_address.delete(0, tk.END)
        
    def get_selected_row(self, event):
        selected_row = self.tree.focus()
        if selected_row:
            data = self.tree.item(selected_row, 'values')
            self.clear_fields()
            self.entry_name.insert(0, data[1])
            self.entry_contact.insert(0, data[2])
            self.entry_address.insert(0, data[3])
            
    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        conn = database.connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM members")
        rows = cursor.fetchall()
        for row in rows:
            self.tree.insert("", tk.END, values=row)
        conn.close()
        
    def register_member(self):
        name = self.entry_name.get()
        contact = self.entry_contact.get()
        address = self.entry_address.get()
        
        if not name or not contact:
            messagebox.showerror("Error", "Name and Contact are required!")
            return
            
        try:
            conn = database.connect_db()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO members (name, contact, address) VALUES (?, ?, ?)",
                           (name, contact, address))
            conn.commit()
            conn.close()
            self.load_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Member Registered Successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to register member: {str(e)}")
            
    def update_member(self):
        selected_row = self.tree.focus()
        if not selected_row:
            messagebox.showerror("Error", "Please select a member to update.")
            return
            
        member_id = self.tree.item(selected_row, 'values')[0]
        name = self.entry_name.get()
        contact = self.entry_contact.get()
        address = self.entry_address.get()
        
        try:
            conn = database.connect_db()
            cursor = conn.cursor()
            cursor.execute("UPDATE members SET name=?, contact=?, address=? WHERE id=?",
                           (name, contact, address, member_id))
            conn.commit()
            conn.close()
            self.load_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Member Updated Successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update member: {str(e)}")
            
    def delete_member(self):
        selected_row = self.tree.focus()
        if not selected_row:
            messagebox.showerror("Error", "Please select a member to delete.")
            return
            
        member_id = self.tree.item(selected_row, 'values')[0]
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this member?"):
            conn = database.connect_db()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM members WHERE id=?", (member_id,))
            conn.commit()
            conn.close()
            self.load_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Member Deleted Successfully!")
