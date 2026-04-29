import tkinter as tk
from ui_login import LoginFrame
from ui_dashboard import DashboardFrame
from ui_books import BooksFrame
from ui_members import MembersFrame
from ui_lending import LendingFrame
from ui_return import ReturnFrame
from ui_fine import FineFrame
from ui_reports import ReportsFrame

class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System")
        self.geometry("900x700")
        self.configure(bg="#F8FAFC")
        
        self.container = tk.Frame(self, bg="#F8FAFC")
        self.container.pack(fill="both", expand=True)
        
        self.frames = {}
        
        frames_to_load = (
            LoginFrame, 
            DashboardFrame, 
            BooksFrame, 
            MembersFrame, 
            LendingFrame, 
            ReturnFrame, 
            FineFrame, 
            ReportsFrame
        )
        
        for F in frames_to_load:
            frame_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[frame_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        self.show_frame("LoginFrame")
        
    def show_frame(self, frame_name):
        frame = self.frames[frame_name]
        frame.tkraise()
        if hasattr(frame, 'on_show'):
            frame.on_show()

if __name__ == "__main__":
    app = LibraryApp()
    app.mainloop()
