# driver login page drivers can only login once they are registered by an admin
import tkinter as tk 
from tkinter import messagebox
from functions import login_driver
from driver_dashboard import Driver_page

class Driver_log(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title("Driver Login")
        self.geometry("300x300")
        self.config(bg="#FDFD96")
        self.Driver_wind_lab= tk.Label(self, text="Driver Login",
                                       font=("Times New Roman",12), 
                                       bg="#FDFD96")
        self.Driver_wind_lab.grid(row=0, column=1, padx=5, pady=9)
        self.Driver_log()

#=========== Driver Login =====================================
    def Driver_log(self):
        # Username label and entry for driver 
        self.driver_label= tk.Label(self, text="Username:", 
                                    bg="#FDFD96")
        self.driver_label.grid(row=1,column=0, padx=9, pady=9)

        self.driver_user_ent= tk.Entry(self)
        self.driver_user_ent.grid(row=1, column=1, padx=9, pady=9)

        #Password label and entry for driver
        self.driver_pass_label= tk.Label(self, text="Password:",
                                         bg="#FDFD96")
        self.driver_pass_label.grid(row=2, column=0, padx=9, pady=9)

        self.driver_pass_ent= tk.Entry(self, show="*")
        self.driver_pass_ent.grid(row=2, column=1, padx=9, pady=9)

        #driver login button 
        self.driver_login_btn= tk.Button(self, text="Login",
                                         activebackground="#F3A3FD",
                                         command=self.driver_logged)
        self.driver_login_btn.grid(row=3, column=1, pady=5)
        
     #=============== Driver Back button =======================
        self.driver_back_btn=tk.Button(self, text="<- Back",
                                       activebackground="#F3A3FD",
                                       command=self.back_driver)
        self.driver_back_btn.grid(row=4, column=1, pady=5)

    def back_driver(self):
        self.destroy()
        self.app.deiconify()   

    def driver_logged(self):
        username= self.driver_user_ent.get()
        password= self.driver_pass_ent.get()

        result= login_driver(username, password)
        if result ==True:
            messagebox.showinfo("Welcome","Welcome to TB-Time")
            self.destroy()
            self.app.withdraw()
            Driver_page(self.app)
        
        else:
            messagebox.showerror("Error", "Please check username or password")


