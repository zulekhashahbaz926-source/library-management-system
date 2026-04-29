import tkinter as tk
from tkinter import messagebox
import database

class LoginFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8FAFC")
        self.controller = controller
        
        center_frame = tk.Frame(self, bg="#ffffff", padx=40, pady=40, relief=tk.RAISED, bd=2)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        title_label = tk.Label(center_frame, text="Library Management System", font=("Helvetica", 18, "bold"), bg="#ffffff", fg="#0F172A")
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        tk.Label(center_frame, text="Username:", font=("Helvetica", 12), bg="#ffffff").grid(row=1, column=0, sticky="e", pady=5, padx=5)
        self.entry_username = tk.Entry(center_frame, font=("Helvetica", 12), width=20)
        self.entry_username.grid(row=1, column=1, pady=5, padx=5)
        
        tk.Label(center_frame, text="Password:", font=("Helvetica", 12), bg="#ffffff").grid(row=2, column=0, sticky="e", pady=5, padx=5)
        self.entry_password = tk.Entry(center_frame, show="*", font=("Helvetica", 12), width=20)
        self.entry_password.grid(row=2, column=1, pady=5, padx=5)
        
        # Show Password Checkbox
        self.show_pwd_var = tk.BooleanVar()
        self.chk_show_pwd = tk.Checkbutton(center_frame, text="Show Password", variable=self.show_pwd_var, command=self.toggle_password, bg="#ffffff", font=("Helvetica", 10))
        self.chk_show_pwd.grid(row=3, column=1, sticky="w", pady=5)
        
        login_btn = tk.Button(center_frame, text="Login", font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white", command=self.login, width=15)
        login_btn.grid(row=4, column=0, columnspan=2, pady=(20, 0))
        
    def toggle_password(self):
        if self.show_pwd_var.get():
            self.entry_password.config(show="")
        else:
            self.entry_password.config(show="*")
            
    def login(self):
        username = self.entry_username.get()
        password = self.entry_password.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
            
        conn = database.connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM admin WHERE username = ? AND password = ?", (username, password))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            messagebox.showinfo("Success", "Login Successful!")
            self.entry_username.delete(0, tk.END)
            self.entry_password.delete(0, tk.END)
            self.controller.show_frame("DashboardFrame")
        else:
            messagebox.showerror("Error", "Invalid Username or Password")
