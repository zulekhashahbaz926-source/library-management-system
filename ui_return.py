import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import database

class ReturnFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8FAFC")
        self.controller = controller
        
        tk.Label(self, text="📥 Book Return", font=("Helvetica", 18, "bold"), bg="#F8FAFC", fg="#0F172A").pack(pady=10)
        
        form_frame = tk.Frame(self, bg="#F8FAFC")
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Select Transaction:", bg="#F8FAFC").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.combo_trans = ttk.Combobox(form_frame, width=50, state="readonly")
        self.combo_trans.grid(row=0, column=1, padx=5, pady=5)
        self.combo_trans.bind("<<ComboboxSelected>>", self.on_trans_select)
        
        tk.Label(form_frame, text="Return Date:", bg="#F8FAFC").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_return_date = tk.Entry(form_frame, width=20)
        self.entry_return_date.grid(row=1, column=1, padx=5, pady=5, sticky="w")
        
        btn_frame = tk.Frame(self, bg="#F8FAFC")
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Return Book", bg="#00BCD4", fg="white", width=20, command=self.return_book).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Refresh", bg="#2196F3", fg="white", width=15, command=self.load_data).grid(row=0, column=1, padx=5)
        
        columns = ("Transaction ID", "Member ID", "Book ID", "Issue Date", "Due Date")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(pady=10, fill="x", padx=20)
        
        tk.Button(self, text="Back to Dashboard", bg="#90CAF9", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)
        
        self.selected_trans_id = None
        self.selected_book_id = None
        self.load_data()
        
    def on_show(self):
        self.load_data()
        
    def load_data(self):
        conn = database.connect_db()
        cursor = conn.cursor()
        
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        cursor.execute('''
            SELECT t.id, m.name, b.title, t.issue_date, t.due_date, t.book_id 
            FROM transactions t
            JOIN members m ON t.member_id = m.id
            JOIN books b ON t.book_id = b.id
            WHERE t.return_date IS NULL
        ''')
        self.transactions = cursor.fetchall()
        
        self.combo_trans['values'] = [f"ID:{t[0]} | {t[1]} | {t[2]} | Due:{t[4]}" for t in self.transactions]
        self.combo_trans.set('')
        
        cursor.execute("SELECT id, member_id, book_id, issue_date, due_date FROM transactions WHERE return_date IS NULL")
        rows = cursor.fetchall()
        for row in rows:
            self.tree.insert("", tk.END, values=row)
            
        conn.close()
        
        self.entry_return_date.config(state=tk.NORMAL)
        self.entry_return_date.delete(0, tk.END)
        self.entry_return_date.insert(0, str(date.today()))
        self.entry_return_date.config(state="readonly")
        
    def on_trans_select(self, event):
        selection = self.combo_trans.get()
        if selection:
            trans_id_str = selection.split(" | ")[0].replace("ID:", "")
            self.selected_trans_id = int(trans_id_str)
            for t in self.transactions:
                if t[0] == self.selected_trans_id:
                    self.selected_book_id = t[5]
                    break
                    
    def return_book(self):
        if not self.selected_trans_id:
            messagebox.showerror("Error", "Please select a transaction.")
            return
            
        return_date = self.entry_return_date.get()
        
        try:
            conn = database.connect_db()
            cursor = conn.cursor()
            
            cursor.execute("UPDATE transactions SET return_date=? WHERE id=?", (return_date, self.selected_trans_id))
            cursor.execute("UPDATE books SET copies = copies + 1 WHERE id=?", (self.selected_book_id,))
            
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Book Returned Successfully! \nPlease visit Fine Calculation module if overdue.")
            self.selected_trans_id = None
            self.selected_book_id = None
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to return book: {str(e)}")
