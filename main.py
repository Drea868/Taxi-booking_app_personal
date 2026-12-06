# Main.py opens the program 
import tkinter as tk 
from cust_login import Customer_log
from admin_login import Admin_log
from driver_login import Driver_log

class TB(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("TB-Time")
        self.geometry("350x300")
        self.config(bg="#FDFD96")

#=========== Allows the user to switch pages once button it clicked========      
        self.pages = {}
        for page in {welcomewidget, cust_Login}:
         self.pages[page.__name__] = page(self)

        self.current_page= None
        self.switch_page("welcomewidget")

    def switch_page(self, name):
        if self.current_page is not None:
            self.current_page.grid_forget()

        self.current_page= self.pages[name]
        self.current_page.grid(row=0, column=1, sticky="nsew")

#==================== Welcome Page =============================
class welcomewidget(tk.Frame):
    def __init__(self, app):
        super().__init__(app)
        self.config(bg="#FDFD96")
        self.app= app
        wel_label= tk.Label(self,text='Welcome to TB-Time',
                              font=("Times New Roman",13), 
                              bg="#FDFD96")
        wel_label.grid(row=1, column=1,padx=109, pady=5)

        wel_slog= tk.Label(self,
                           text="Where you book and we're on time!",
                                bg="#FDFD96")
        wel_slog.grid(row=2,column=1,padx=12, pady=5)


class cust_Login(tk.Frame):
     def __init__(self, app):
         super().__init__(app)
         self.app= app
        
# =============== Customer side ==================================
         customer_label=tk.Label(text="Customer Portal",
                                 font=("Times New Roman",12),
                                    bg="#FDFD96")
         customer_label.grid(row=1,column=1)
            # work on that file first 
         customer_btn= tk.Button(text="Customer ",
                                        activebackground="#F3A3FD",
                                        command=self.open_login
                                        )
         customer_btn.grid(row=2, column=1,pady=5)

#=============== Admin side ======================================
         admin_label= tk.Label(text="Admin portal", 
                               font=("Times New Roman",12),
                               bg="#FDFD96")
         admin_label.grid(row=3, column=1, pady=5)

         admin_btn= tk.Button(text="Admin", 
                              activebackground="#F3A3FD",
                              command=self.admin_open 
                              )
         admin_btn.grid(row=4, column=1)

    # =========== Driver side ===========================
         driver_label= tk.Label(text="Driver portal",
                                font=("Times New Roman",12),
                                bg="#FDFD96")
         driver_label.grid(row=5, column=1, padx=120, pady=5)
         driver_btn= tk.Button(text="Driver ",
                               activebackground="#F3A3FD", 
                               command=self.driver_open)
         driver_btn.grid(row=6, column=1)

# opens the customer login page and hides the main window when login is opened 
     def open_login(self):
        self.app.withdraw()
        Customer_log(self.app)

# opens the admin login page when button is clicked and hides the main window
     def admin_open(self):
         self.app.withdraw()
         Admin_log(self.app)

#opens the driver login page when button is clicked also hides the main window
     def driver_open(self):
         self.app.withdraw()
         Driver_log(self.app)
    

if __name__ == "__main__":
    app= TB()
    app.mainloop()