import tkinter as tk
from tkinter import ttk, messagebox
import database

class BooksFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8FAFC")
        self.controller = controller
        
        tk.Label(self, text="📖 Add / Remove Books", font=("Helvetica", 18, "bold"), bg="#F8FAFC", fg="#0F172A").pack(pady=10)
        
        form_frame = tk.Frame(self, bg="#F8FAFC")
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Book Title:", bg="#F8FAFC").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_title = tk.Entry(form_frame, width=30)
        self.entry_title.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Author:", bg="#F8FAFC").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.entry_author = tk.Entry(form_frame, width=30)
        self.entry_author.grid(row=0, column=3, padx=5, pady=5)
        
        tk.Label(form_frame, text="ISBN:", bg="#F8FAFC").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_isbn = tk.Entry(form_frame, width=30)
        self.entry_isbn.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Category:", bg="#F8FAFC").grid(row=1, column=2, padx=5, pady=5, sticky="e")
        self.entry_category = tk.Entry(form_frame, width=30)
        self.entry_category.grid(row=1, column=3, padx=5, pady=5)
        
        tk.Label(form_frame, text="Copies:", bg="#F8FAFC").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.entry_copies = tk.Entry(form_frame, width=30)
        self.entry_copies.grid(row=2, column=1, padx=5, pady=5)
        
        btn_frame = tk.Frame(self, bg="#F8FAFC")
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Add Book", bg="#4CAF50", fg="white", width=15, command=self.add_book).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Update Book", bg="#FF9800", fg="white", width=15, command=self.update_book).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Delete Book", bg="#F44336", fg="white", width=15, command=self.delete_book).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Search Book", bg="#2196F3", fg="white", width=15, command=self.search_book).grid(row=0, column=3, padx=5)
        tk.Button(btn_frame, text="Clear", bg="#9E9E9E", fg="white", width=10, command=self.clear_fields).grid(row=0, column=4, padx=5)
        
        columns = ("ID", "Title", "Author", "ISBN", "Category", "Copies")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(pady=10, fill="x", padx=20)
        self.tree.bind("<ButtonRelease-1>", self.get_selected_row)
        
        tk.Button(self, text="Back to Dashboard", bg="#90CAF9", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)
        
        self.load_data()
        
    def on_show(self):
        self.load_data()
        
    def clear_fields(self):
        self.entry_title.delete(0, tk.END)
        self.entry_author.delete(0, tk.END)
        self.entry_isbn.delete(0, tk.END)
        self.entry_category.delete(0, tk.END)
        self.entry_copies.delete(0, tk.END)
        
    def get_selected_row(self, event):
        selected_row = self.tree.focus()
        if selected_row:
            data = self.tree.item(selected_row, 'values')
            self.clear_fields()
            self.entry_title.insert(0, data[1])
            self.entry_author.insert(0, data[2])
            self.entry_isbn.insert(0, data[3])
            self.entry_category.insert(0, data[4])
            self.entry_copies.insert(0, data[5])
            
    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        conn = database.connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books")
        rows = cursor.fetchall()
        for row in rows:
            self.tree.insert("", tk.END, values=row)
        conn.close()
        
    def add_book(self):
        title = self.entry_title.get()
        author = self.entry_author.get()
        isbn = self.entry_isbn.get()
        category = self.entry_category.get()
        copies = self.entry_copies.get()
        
        if not title or not isbn or not copies:
            messagebox.showerror("Error", "Title, ISBN, and Copies are required!")
            return
            
        try:
            conn = database.connect_db()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO books (title, author, isbn, category, copies) VALUES (?, ?, ?, ?, ?)",
                           (title, author, isbn, category, int(copies)))
            conn.commit()
            conn.close()
            self.load_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Book Added Successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add book. ISBN might exist. Error: {str(e)}")
            
    def update_book(self):
        selected_row = self.tree.focus()
        if not selected_row:
            messagebox.showerror("Error", "Please select a book from the list to update.")
            return
            
        book_id = self.tree.item(selected_row, 'values')[0]
        title = self.entry_title.get()
        author = self.entry_author.get()
        isbn = self.entry_isbn.get()
        category = self.entry_category.get()
        copies = self.entry_copies.get()
        
        try:
            conn = database.connect_db()
            cursor = conn.cursor()
            cursor.execute("UPDATE books SET title=?, author=?, isbn=?, category=?, copies=? WHERE id=?",
                           (title, author, isbn, category, int(copies), book_id))
            conn.commit()
            conn.close()
            self.load_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Book Updated Successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update book: {str(e)}")
            
    def delete_book(self):
        selected_row = self.tree.focus()
        if not selected_row:
            messagebox.showerror("Error", "Please select a book from the list to delete.")
            return
            
        book_id = self.tree.item(selected_row, 'values')[0]
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this book?"):
            conn = database.connect_db()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM books WHERE id=?", (book_id,))
            conn.commit()
            conn.close()
            self.load_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Book Deleted Successfully!")
            
    def search_book(self):
        isbn = self.entry_isbn.get()
        title = self.entry_title.get()
        
        conn = database.connect_db()
        cursor = conn.cursor()
        
        if isbn:
            cursor.execute("SELECT * FROM books WHERE isbn LIKE ?", ('%'+isbn+'%',))
        elif title:
            cursor.execute("SELECT * FROM books WHERE title LIKE ?", ('%'+title+'%',))
        else:
            messagebox.showinfo("Info", "Please enter ISBN or Title to search.")
            conn.close()
            return
            
        rows = cursor.fetchall()
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        for row in rows:
            self.tree.insert("", tk.END, values=row)
            
        conn.close()
