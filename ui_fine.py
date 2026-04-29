import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import database

class FineFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8FAFC")
        self.controller = controller
        
        tk.Label(self, text="💰 Fine Calculation", font=("Helvetica", 18, "bold"), bg="#F8FAFC", fg="#0F172A").pack(pady=10)
        
        form_frame = tk.Frame(self, bg="#F8FAFC")
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Select Returned Transaction:", bg="#F8FAFC").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.combo_trans = ttk.Combobox(form_frame, width=50, state="readonly")
        self.combo_trans.grid(row=0, column=1, padx=5, pady=5)
        self.combo_trans.bind("<<ComboboxSelected>>", self.on_trans_select)
        
        tk.Label(form_frame, text="Due Date:", bg="#F8FAFC").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.lbl_due = tk.Label(form_frame, text="YYYY-MM-DD", font=("Helvetica", 12), bg="#ffffff", width=20, relief="sunken")
        self.lbl_due.grid(row=1, column=1, padx=5, pady=5, sticky="w")
        
        tk.Label(form_frame, text="Return Date:", bg="#F8FAFC").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.lbl_return = tk.Label(form_frame, text="YYYY-MM-DD", font=("Helvetica", 12), bg="#ffffff", width=20, relief="sunken")
        self.lbl_return.grid(row=2, column=1, padx=5, pady=5, sticky="w")
        
        tk.Label(form_frame, text="Calculated Fine (Rs):", bg="#F8FAFC").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.lbl_fine = tk.Label(form_frame, text="0.0", font=("Helvetica", 14, "bold"), fg="red", bg="#ffffff", width=17, relief="sunken")
        self.lbl_fine.grid(row=3, column=1, padx=5, pady=5, sticky="w")
        
        btn_frame = tk.Frame(self, bg="#F8FAFC")
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Calculate Fine", bg="#F44336", fg="white", width=20, command=self.calculate_fine).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Save Fine", bg="#4CAF50", fg="white", width=15, command=self.save_fine).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Refresh", bg="#2196F3", fg="white", width=15, command=self.load_data).grid(row=0, column=2, padx=5)
        
        tk.Button(self, text="Back to Dashboard", bg="#90CAF9", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=20)
        
        self.selected_trans_id = None
        self.calculated_fine = 0.0
        self.load_data()
        
    def on_show(self):
        self.load_data()
        
    def load_data(self):
        conn = database.connect_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT t.id, m.name, b.title, t.due_date, t.return_date, t.fine 
            FROM transactions t
            JOIN members m ON t.member_id = m.id
            JOIN books b ON t.book_id = b.id
            WHERE t.return_date IS NOT NULL
        ''')
        self.transactions = cursor.fetchall()
        
        self.combo_trans['values'] = [f"ID:{t[0]} | {t[1]} | Due:{t[3]} | Ret:{t[4]} | Fine:{t[5]}" for t in self.transactions]
        self.combo_trans.set('')
        conn.close()
        
        self.lbl_due.config(text="YYYY-MM-DD")
        self.lbl_return.config(text="YYYY-MM-DD")
        self.lbl_fine.config(text="0.0")
        self.selected_trans_id = None
        self.calculated_fine = 0.0
        
    def on_trans_select(self, event):
        selection = self.combo_trans.get()
        if selection:
            trans_id_str = selection.split(" | ")[0].replace("ID:", "")
            self.selected_trans_id = int(trans_id_str)
            for t in self.transactions:
                if t[0] == self.selected_trans_id:
                    self.lbl_due.config(text=t[3])
                    self.lbl_return.config(text=t[4])
                    self.lbl_fine.config(text=str(t[5]))
                    break
                    
    def calculate_fine(self):
        if not self.selected_trans_id:
            messagebox.showerror("Error", "Please select a returned transaction.")
            return
            
        due_str = self.lbl_due.cget("text")
        return_str = self.lbl_return.cget("text")
        
        try:
            due_date = datetime.strptime(due_str, "%Y-%m-%d").date()
            return_date = datetime.strptime(return_str, "%Y-%m-%d").date()
            
            delta = return_date - due_date
            late_days = delta.days
            
            if late_days > 0:
                self.calculated_fine = late_days * 10.0
            else:
                self.calculated_fine = 0.0
                
            self.lbl_fine.config(text=f"{self.calculated_fine} Rs")
            messagebox.showinfo("Calculation Complete", f"Late Days: {max(0, late_days)}\nFine: {self.calculated_fine} Rs")
            
        except Exception as e:
            messagebox.showerror("Error", f"Date parsing error: {str(e)}")
            
    def save_fine(self):
        if not self.selected_trans_id:
            messagebox.showerror("Error", "Please select a transaction.")
            return
            
        try:
            conn = database.connect_db()
            cursor = conn.cursor()
            cursor.execute("UPDATE transactions SET fine=? WHERE id=?", (self.calculated_fine, self.selected_trans_id))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Fine updated in database!")
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save fine: {str(e)}")
