
import tkinter as tk 
from tkinter import ttk, messagebox


class Admin_page(tk.Toplevel):
    def __init__(self):
        super().__init__()

        self.title("Administration")
        self.geometry("550x450")
        self.config( bg="Lightblue")

        self.admin_frame= tk.Frame(self,
                                   bd=2,
                                   padx=5,
                                   pady=5,
                                   bg="darkblue")
        self.admin_frame.grid(row=0, column=0, padx=9, pady=9)

        self. manage_book= tk.Button(self.admin_frame, 
                                     text="Manage Booking", 
                                     font=("Times New Roman",13),
                                     activebackground="orange",
                                     activeforeground="darkblue",
                                     command=self.manage_booking)
        self.manage_book.grid(row=1, column=1, padx=2, pady=2)

        self.assign_drive= tk.Button(self.admin_frame,
                                     text="Assign Driver", 
                                     font=("Times New Roman",13),
                                     activebackground="orange", 
                                     foreground="darkblue",
                                     command=self.Assign_driver)
        self.assign_drive.grid(row=1, column=2, padx=2, pady=2)

        self.register_drive= tk.Button(self.admin_frame,
                                                     text="Register Driver", 
                                                     font=("Times New Roman",13),
                                                     activebackground="orange",
                                                     command=self.Register_driver)
        self.register_drive.grid(row=1, column=3)

        
        #=========================== Log out button ==========================================
        self.log_out= tk.Button(self.admin_frame, 
                                    text="Log Out", 
                                    font=("Times New Roman",13),
                                      activebackground="orange", 
                                      command=self.admin_logout)
        self.log_out.grid(row=1, column=5)

        self.page= tk.Frame(self, bg="lightblue")
        self.page.grid(row=1, column=0)

    def Clear_a_page(self):
        for widget in self.page.winfo_children():
            widget.destroy()

    def manage_booking(self):

        self.Clear_a_page()

        self.manage_frame(self.page, padx=5, pady=5)
        self.manage_frame.grid()

        self.manage_book_lab= tk.Label(self.manage_frame,
                                        text="Manage Bookings", 
                                        font=("Times New Roman",12))
        self.manage_book_lab.grid(row=2, column=1, padx=5, pady=5)
        self.manage_display= ttk.Treeview(self.manage_frame, 
                                          columns='column',
                                            show="headings")
        self.manage_display.grid(row=3, column=1, padx=3, pady=3)
        self.manage_display['column']= ("Booking ID", "User ID", "Driver ID", "Pickup Location", "Dropoff Location", "Pickup time/Date", "Booking Fare","Booking Status")
        self.manage_display.column("#0", anchor="w")
        self.manage_display.column("Booking ID", width=70, anchor= "w")
        self.manage_display.column("User ID", width=70, anchor="w")
        self.manage_display.column("Driver ID", width=70,anchor="w")
        self.manage_display.column("Pickup Location", width=100, anchor="w")
        self.manage_display.column("Dropoff Location",width=100,anchor="w")
        self.manage_display.column("Pickup time/Date",width= 100,anchor="w")
        self.manage_display.column("Booking Fare", width= 90, anchor="w")
        self.manage_display.column("Booking Status", width=100, anchor="w")
            
        
        self.manage_display.heading("#0", text="")
        self.manage_display.heading("Booking ID", text="Booking ID")
        self.manage_display.heading("User ID", text="User ID")
        self.manage_display.heading("Driver ID", text="Driver ID")
        self.manage_display.heading("Pickup Location", text="Pickup Location")
        self.manage_display.heading("Dropoff Location", text="Dropoff Location")
        self.manage_display.heading("Pickup time/Date", text="Pickup time/Date")
        self.manage_display.heading("Booking Fare", text="Booking Fare")
        self.manage_display.heading("Booking Status", text="Booking Status")

    def Assign_driver(self):
        self.Clear_a_page()

        self.assign_frame= tk.Frame(self.page, padx=5, pady=5)
        self.assign_frame.grid()

        self.assign_label= tk.Label(self.assign_frame,
                                     text="Assign Driver", 
                                     font=("Times New Roman",13))
        self.assign_label.grid(row=2, column=1)

        self.assign_display= ttk.Treeview(self.assign_frame, 
                                                  columns='column',
                                                    show="headings")
        self.assign_display.grid(row=3, column=1, padx=3, pady=3)
        self.assign_display['column']= ("Driver ID", "User ID","Drivers License","Driver Status")
        self.assign_display.column("#0", anchor="w")
        self.assign_display.column("User ID", width=70, anchor="w")
        self.assign_display.column("Driver ID", width=70,anchor="w")
        self.assign_display.column("Drivers License", width= 90, anchor="w")
        self.assign_display.column("Driver Status", width=100, anchor="w")
            
        
        self.assign_display.heading("#0", text="")
        self.assign_display.heading("User ID", text="User ID")
        self.assign_display.heading("Driver ID", text="Driver ID")
        self.assign_display.heading("Drivers License", text= "Drivers License")
        self.assign_display.heading("Driver Status", text="Driver Status")

    def Register_driver(self):
        self.Clear_a_page()

        self.registration_frame= tk.Frame(self.page, padx=5, pady=5)
        self.registration_frame.grid()

        self.reg_driver= tk.Label(self.registration_frame, 
                                     text="Register Driver", 
                                     font=("Times New Roman",13))
        self.reg_driver.grid(row=2, column=1, padx=2, pady=2)

        self.regist_driver_n= tk.Label(self.registration_frame, text="Full Name:")
        self.regist_driver_n.grid(row=3, column=0)
        self.reg_driver_ent= tk.Entry(self.registration_frame)
        self.reg_driver_ent.grid(row=3, column=1, padx=2, pady=5)

        self.regist_d_email= tk.Label(self.registration_frame, 
                                      text="Email:")
        self.regist_d_email.grid(row=4, column=0)
        self.regist_email_ent= tk.Entry(self.registration_frame)
        self.regist_email_ent.grid(row=4, column=1, padx=2, pady=5)

        self.regist_d_username= tk.Label(self.registration_frame, 
                                            text="Username:")
        self.regist_d_username.grid(row=5, column=0, padx=2, pady=2)

        self.regist_d_password= tk.Label(self.registration_frame, 
                                            text="Password")
        self.regist_d_password.grid(row=5, column=0, padx=2, pady=2)
        self.regist_password_ent= tk.Entry(self.registration_frame)
        self.regist_password_ent.grid(row=5,column=1, padx=2, pady=2)

        self.regist_d_phonen= tk.Label(self.registration_frame, 
                                        text="Phone Number:")
        self.regist_d_phonen.grid(row=6, column=0, padx=2, pady=2)
        self.regist_phone_ent= tk.Entry(self.registration_frame)
        self.regist_phone_ent.grid(row=6, column=1, padx=2, pady=2)

        self.regist_d_address= tk.Label(self.registration_frame, 
                                        text="Address:")
        self.regist_d_address.grid(row=7, column=0, padx=2, pady=2)
        self.regist_address_ent= tk.Entry(self.registration_frame)
        self.regist_address_ent.grid(row=7, column=1, padx=2, pady=2)
        
        self.regist_d_btn= tk.Button(self.registration_frame, 
                                     text="Register Driver",
                                      font=("Times New Roman",12), activebackground="orange" )
        self.regist_d_btn.grid(row=8, column=1, padx=2, pady=5)

    def admin_logout(self):
        self.destroy()

    

