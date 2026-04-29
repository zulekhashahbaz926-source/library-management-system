import tkinter as tk

class DashboardFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8FAFC")
        self.controller = controller
        
        title_label = tk.Label(self, text="Dashboard / Main Menu", font=("Helvetica", 24, "bold"), bg="#F8FAFC", fg="#0F172A")
        title_label.pack(pady=(40, 30))
        
        btn_frame = tk.Frame(self, bg="#F8FAFC")
        btn_frame.pack()
        
        btn_font = ("Helvetica", 14)
        btn_width = 25
        btn_pady = 10
        
        tk.Button(btn_frame, text="📖 Add/Remove Books", font=btn_font, width=btn_width, bg="#2196F3", fg="white", 
                  command=lambda: controller.show_frame("BooksFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="👤 Member Registration", font=btn_font, width=btn_width, bg="#FF9800", fg="white", 
                  command=lambda: controller.show_frame("MembersFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="📤 Book Lending", font=btn_font, width=btn_width, bg="#9C27B0", fg="white", 
                  command=lambda: controller.show_frame("LendingFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="📥 Book Return", font=btn_font, width=btn_width, bg="#00BCD4", fg="white", 
                  command=lambda: controller.show_frame("ReturnFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="💰 Fine Calculation", font=btn_font, width=btn_width, bg="#F44336", fg="white", 
                  command=lambda: controller.show_frame("FineFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="📊 Reports", font=btn_font, width=btn_width, bg="#607D8B", fg="white", 
                  command=lambda: controller.show_frame("ReportsFrame")).pack(pady=btn_pady)
                  
        tk.Button(self, text="Logout", font=("Helvetica", 12), width=15, bg="#90CAF9", fg="black",
                  command=lambda: controller.show_frame("LoginFrame")).pack(pady=(40, 0))
