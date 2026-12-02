# admin login page admins can only login there is no registration for them 
import tkinter as tk 
from admin_dashboard import Admin_page

class Admin_log(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app= app
        self.config(bg="lightblue")
        self.geometry("300x300")
        self.wind_label= tk.Label(self, text="Admin Login",
                             font=("Times New Roman",13),
                             bg= "lightblue")
        
        self.wind_label.grid(row=0, column=1, padx=5, pady=9)
        self.Admin_log()

# ============== Admin Login ======================================
#=========== Allows admin to inpu their username and password =====
    def Admin_log(self):
        self.admin_label= tk.Label(self, text="Username:", 
                                   bg= "lightblue")
        self.admin_label.grid(row=1,column=0, padx=9, pady=9)

        self.admin_ent= tk.Entry(self)
        self.admin_ent.grid(row=1, column=1, padx=9, pady=9)

        self.admin_passlab= tk.Label(self, text="Password:",
                                     show="*",
                                     bg= "lightblue" )
        self.admin_passlab.grid(row=2, column=0, padx=9, pady=9)

        self.admin_passent= tk.Entry(self)
        self.admin_passent.grid(row=2, column=1, padx=9, pady=9)
#=================== Admin Login Button =========================
        self.admin_logbtn= tk.Button(self, text="Login",
                                     activebackground="orange",
                                     command=self.Admin_dash
                                     )
        self.admin_logbtn.grid(row=3, column=1,pady=5, padx=5)

#================== Admin Page =================================
    def Admin_dash(self):
        self.app.withdraw()
        Admin_page()

# =================== Admin Back ===============================
# allows admin to go back to welcome page 
        self.back_adminbnt= tk.Button(self, text="<- Back", 
                                       activebackground="orange",
                                       command=self.back_admin)
        self.back_adminbnt.grid(row=4, column=1,pady=5)

# ============= Destroys the admin log page to go back to the welcome page  =================
    def back_admin(self):
        self.destroy()
        self.app.deiconify()