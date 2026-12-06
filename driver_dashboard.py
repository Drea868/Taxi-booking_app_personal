import tkinter as tk
from tkinter import messagebox,ttk

class Driver_page(tk.Toplevel):
    def __init__(self,app):
        super().__init__(app)

        self.app = app
        self.title("Driver")
        self.geometry("500x450")
        self.config(bg="#FDFD96")
        self.open= False

        self.drive_frame= tk.Frame(self, 
                                   bd=2,
                                   padx=5,
                                   pady=5,
                                   bg="darkviolet")
        self.drive_frame.grid()
        self.drive_frame.grid_columnconfigure(1, weight=1)
        self.drive_frame.grid_columnconfigure(4, weight=1)

        self.assigned_btn= tk.Button(self.drive_frame, 
                                        text="Assigned",
                                        font=("Times New Roman",13),
                                        activebackground="#F3A3FD", 
                                        command=self.assigned_b)
        self.assigned_btn.grid(row=1, column=1)


#=========================== Log out button ==========================================
        self.log_out= tk.Button(self.drive_frame, 
                            text="Log Out", 
                            font=("Times New Roman",13),
                                activebackground="#F3A3FD", 
                                command=self.Log_out)
        self.log_out.grid(row=1, column=4)

      
           
       
   #=========================== Assigned frame for driver ==================================
   
    def assigned_b(self):

        if self.open:
            return 
        self.open = True
        
        self.assigned_frame= tk.Frame(self)
        self.assigned_frame.grid(row=1, column=0)
        self.assigned_label= tk.Label(self.assigned_frame, text="Assigned Bookings")
        self.assigned_label.grid(row=2,column=1)

        self.assigned_display= ttk.Treeview(self.assigned_frame, columns='column', show= "headings")
        self.assigned_display.grid(row=3, column=1, padx=2, pady=2)

        self.assigned_display['column']=("Booking ID", "User ID","Driver ID","Pickup Location", "Dropoff Location", "Pickup Date", "Pickup Time", "Booking fare", "Booking Status")
        self.assigned_display.column("#0",width=70,anchor="w")
        self.assigned_display.column("Booking ID", width=70, anchor="w")
        self.assigned_display.column("User ID",width=70, anchor="w")
        self.assigned_display.column("Driver ID",width=70, anchor="w")
        self.assigned_display.column("Pickup Location",width=100, anchor="w")
        self.assigned_display.column("Dropoff Location",width=100,anchor="w")
        self.assigned_display.column("Pickup Date",width=90,anchor="w")
        self.assigned_display.column("Pickup Time",width=90, anchor="w")
        self.assigned_display.column("Booking fare",width=90, anchor="w")
        self.assigned_display.column("Booking Status",width=90, anchor="w")

        self.assigned_display.heading("#0", text="")
        self.assigned_display.heading("Booking ID", text="Booking ID")
        self.assigned_display.heading("User ID", text="User ID")
        self.assigned_display.heading("Driver ID", text="Driver ID")
        self.assigned_display.heading("Pickup Location", text="Pickup Location")
        self.assigned_display.heading("Dropoff Location", text="Dropoff Location")
        self.assigned_display.heading("Pickup Date", text="Pickup Date")
        self.assigned_display.heading("Pickup Time", text="Pickup Time")
        self.assigned_display.heading("Booking fare", text="Booking fare")
        self.assigned_display.heading("Booking Status", text="Booking Status")
    
#======================= Button for drive to confirm complete============================
        self.complete_btn=tk.Button(self.assigned_frame,
                                     text="Complete", 
                                    activebackground="#F3A3FD")
        self.complete_btn.grid(row=5, column=1, padx=5, pady=5)

#================================= Allows driver to enter the fare========================
        self.fare_ent=tk.Entry(self.assigned_frame)
        self.fare_ent.grid(row=7, column=1, padx=5, pady=5)
        self.fare_ent.insert(0,"Enter fare")# shows a text in the entry box 

#============================== Confirmation button for fare=============================
        self.confirm_fare= tk.Button(self.assigned_frame, 
                                     text="Confirm fare", 
                                     activebackground="#F3A3FD")
        self.confirm_fare.grid(row=8, column=1,padx=5, pady=5)

#=========================== Log out button ==============================================
    def Log_out(self):
        self.destroy()
        self.app.deiconify()
        