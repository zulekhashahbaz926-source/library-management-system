import tkinter as tk
from tkinter import ttk, messagebox
import database

class ReportsFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8FAFC")
        self.controller = controller
        
        tk.Label(self, text="📊 Inventory Reports", font=("Helvetica", 18, "bold"), bg="#F8FAFC", fg="#0F172A").pack(pady=10)
        
        summary_frame = tk.Frame(self, bg="#ffffff", bd=2, relief="groove", padx=20, pady=20)
        summary_frame.pack(pady=10, fill="x", padx=50)
        
        self.lbl_total = tk.Label(summary_frame, text="Total Books: 0", font=("Helvetica", 14), bg="#ffffff")
        self.lbl_total.grid(row=0, column=0, padx=20, pady=10, sticky="w")
        
        self.lbl_issued = tk.Label(summary_frame, text="Issued Books: 0", font=("Helvetica", 14), bg="#ffffff")
        self.lbl_issued.grid(row=0, column=1, padx=20, pady=10, sticky="w")
        
        self.lbl_available = tk.Label(summary_frame, text="Available Copies: 0", font=("Helvetica", 14), bg="#ffffff")
        self.lbl_available.grid(row=1, column=0, padx=20, pady=10, sticky="w")
        
        self.lbl_members = tk.Label(summary_frame, text="Total Members: 0", font=("Helvetica", 14), bg="#ffffff")
        self.lbl_members.grid(row=1, column=1, padx=20, pady=10, sticky="w")
        
        tk.Button(self, text="Generate / Refresh Report", bg="#607D8B", fg="white", width=25, font=("Helvetica", 12), command=self.generate_report).pack(pady=10)
        
        tk.Label(self, text="Members List:", font=("Helvetica", 14, "bold"), bg="#F8FAFC").pack(pady=(10,0))
        
        columns = ("ID", "Name", "Contact", "Address")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=8)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(pady=5, fill="x", padx=20)
        
        tk.Button(self, text="Back to Dashboard", bg="#90CAF9", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)
        
        self.generate_report()
        
    def on_show(self):
        self.generate_report()
        
    def generate_report(self):
        try:
            conn = database.connect_db()
            cursor = conn.cursor()
            
            cursor.execute("SELECT SUM(copies) FROM books")
            available_copies = cursor.fetchone()[0] or 0
            
            cursor.execute("SELECT COUNT(*) FROM books")
            total_titles = cursor.fetchone()[0] or 0
            
            cursor.execute("SELECT COUNT(*) FROM transactions WHERE return_date IS NULL")
            issued_books = cursor.fetchone()[0] or 0
            
            total_inventory = available_copies + issued_books
            
            cursor.execute("SELECT COUNT(*) FROM members")
            total_members = cursor.fetchone()[0] or 0
            
            self.lbl_total.config(text=f"Total Book Inventory: {total_inventory} (Titles: {total_titles})")
            self.lbl_issued.config(text=f"Currently Issued Books: {issued_books}")
            self.lbl_available.config(text=f"Available Copies in Library: {available_copies}")
            self.lbl_members.config(text=f"Total Registered Members: {total_members}")
            
            for item in self.tree.get_children():
                self.tree.delete(item)
            cursor.execute("SELECT * FROM members")
            for row in cursor.fetchall():
                self.tree.insert("", tk.END, values=row)
                
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate report: {str(e)}")
