import tkinter as tk

class DashboardFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#E3F2FD")
        self.controller = controller
        
        title_label = tk.Label(self, text="Dashboard / Main Menu", font=("Segoe UI", 24, "bold"), bg="#E3F2FD", fg="#0D47A1")
        title_label.pack(pady=(40, 30))
        
        btn_frame = tk.Frame(self, bg="#E3F2FD")
        btn_frame.pack()
        
        btn_font = ("Segoe UI", 14)
        btn_width = 25
        btn_pady = 10
        
        tk.Button(btn_frame, text="📖 Add/Remove Books", font=btn_font, width=btn_width, bg="#1976D2", fg="white", 
                  command=lambda: controller.show_frame("BooksFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="👤 Member Registration", font=btn_font, width=btn_width, bg="#F57C00", fg="white", 
                  command=lambda: controller.show_frame("MembersFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="📤 Book Lending", font=btn_font, width=btn_width, bg="#7B1FA2", fg="white", 
                  command=lambda: controller.show_frame("LendingFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="📥 Book Return", font=btn_font, width=btn_width, bg="#0097A7", fg="white", 
                  command=lambda: controller.show_frame("ReturnFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="💰 Fine Calculation", font=btn_font, width=btn_width, bg="#D32F2F", fg="white", 
                  command=lambda: controller.show_frame("FineFrame")).pack(pady=btn_pady)
                  
        tk.Button(btn_frame, text="📊 Reports", font=btn_font, width=btn_width, bg="#455A64", fg="white", 
                  command=lambda: controller.show_frame("ReportsFrame")).pack(pady=btn_pady)
                  
        tk.Button(self, text="Logout", font=("Segoe UI", 12), width=15, bg="#BBDEFB", fg="black",
                  command=lambda: controller.show_frame("LoginFrame")).pack(pady=(40, 0))
