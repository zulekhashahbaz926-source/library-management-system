import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, timedelta
import database

class LendingFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8FAFC")
        self.controller = controller
        
        tk.Label(self, text="📤 Book Lending", font=("Helvetica", 18, "bold"), bg="#F8FAFC", fg="#0F172A").pack(pady=10)
        
        form_frame = tk.Frame(self, bg="#F8FAFC")
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Member:", bg="#F8FAFC").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.combo_member = ttk.Combobox(form_frame, width=37, state="readonly")
        self.combo_member.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Book:", bg="#F8FAFC").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.combo_book = ttk.Combobox(form_frame, width=37, state="readonly")
        self.combo_book.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Issue Date:", bg="#F8FAFC").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.entry_issue_date = tk.Entry(form_frame, width=40)
        self.entry_issue_date.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Due Date:", bg="#F8FAFC").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.entry_due_date = tk.Entry(form_frame, width=40)
        self.entry_due_date.grid(row=3, column=1, padx=5, pady=5)
        
        btn_frame = tk.Frame(self, bg="#F8FAFC")
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Issue Book", bg="#9C27B0", fg="white", width=20, command=self.issue_book).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Refresh Lists", bg="#2196F3", fg="white", width=15, command=self.load_data).grid(row=0, column=1, padx=5)
        
        columns = ("Transaction ID", "Member ID", "Book ID", "Issue Date", "Due Date")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(pady=10, fill="x", padx=20)
        
        tk.Button(self, text="Back to Dashboard", bg="#90CAF9", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)
        
        self.load_data()
        
    def on_show(self):
        self.load_data()
        
    def load_data(self):
        conn = database.connect_db()
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, name FROM members")
        self.members_list = cursor.fetchall()
        self.combo_member['values'] = [f"{m[0]} - {m[1]}" for m in self.members_list]
        
        cursor.execute("SELECT id, title, copies FROM books WHERE copies > 0")
        self.books_list = cursor.fetchall()
        self.combo_book['values'] = [f"{b[0]} - {b[1]} (Copies: {b[2]})" for b in self.books_list]
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        cursor.execute("SELECT id, member_id, book_id, issue_date, due_date FROM transactions WHERE return_date IS NULL")
        rows = cursor.fetchall()
        for row in rows:
            self.tree.insert("", tk.END, values=row)
            
        conn.close()
        
        self.entry_issue_date.config(state=tk.NORMAL)
        self.entry_issue_date.delete(0, tk.END)
        self.entry_issue_date.insert(0, str(date.today()))
        self.entry_issue_date.config(state="readonly")
        
        self.entry_due_date.config(state=tk.NORMAL)
        self.entry_due_date.delete(0, tk.END)
        self.entry_due_date.insert(0, str(date.today() + timedelta(days=14)))
        self.entry_due_date.config(state="readonly")
        
    def issue_book(self):
        member_val = self.combo_member.get()
        book_val = self.combo_book.get()
        issue_date = self.entry_issue_date.get()
        due_date = self.entry_due_date.get()
        
        if not member_val or not book_val:
            messagebox.showerror("Error", "Please select both Member and Book")
            return
            
        member_id = int(member_val.split(" - ")[0])
        book_id = int(book_val.split(" - ")[0])
        
        try:
            conn = database.connect_db()
            cursor = conn.cursor()
            
            cursor.execute("SELECT copies FROM books WHERE id=?", (book_id,))
            copies = cursor.fetchone()[0]
            
            if copies > 0:
                cursor.execute("UPDATE books SET copies = copies - 1 WHERE id=?", (book_id,))
                cursor.execute("INSERT INTO transactions (member_id, book_id, issue_date, due_date) VALUES (?, ?, ?, ?)",
                               (member_id, book_id, issue_date, due_date))
                conn.commit()
                messagebox.showinfo("Success", "Book Issued Successfully!")
                self.load_data()
            else:
                messagebox.showerror("Error", "Book is out of stock!")
                
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to issue book: {str(e)}")
