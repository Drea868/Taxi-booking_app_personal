# customer dashboard where they can make bookings, view bookings, cancel bookings and view their profile
import tkinter as tk 
from tkinter import ttk,messagebox
from functions import Book_a_trip,customer_bookingv,customer_cancel,cancel_bookingv
class Customer_page(tk.Toplevel):
  def __init__(self, app,user_id):
     super().__init__()
     self.app = app
     self.user_id = user_id
     
     self.title("Customer")
     self.geometry("550x450")
     self.config(bg="#FDFD96")

     

#====================== Frame acts as a container for the buttons ==================
     self.wel_frame= tk.Frame(self, 
                                     bd=2, 
                                     padx=5, 
                                     pady=5, 
                                     bg="#D05DDF")
     self.wel_frame.grid(row=0, column=0, padx=9, pady=9)

     self.wel_frame.grid_columnconfigure(1, weight=1)
     self.wel_frame.grid_columnconfigure(2, weight=1)
     self.wel_frame.grid_columnconfigure(3, weight=1)
    
#======================= Make booking buttton ======================================= 
     self.book_btn= tk.Button(self.wel_frame, 
                                    text="Make Booking",
                                    font=("Times New Roman",13),
                                    activebackground="#F3A3FD", 
                                    command=self.make_booking)
     self.book_btn.grid(row=1, column=1)

#================  View booking button ============================================= 
     self.view_book_btn= tk.Button(self.wel_frame,
                                          text="View Booking",
                                          font=("Times New Roman",13),
                                          activebackground="#F3A3FD",
                                          command=self.view_booking)
     self.view_book_btn.grid(row=1, column=2)

     self.cancel_book= tk.Button(self.wel_frame, 
                                 text="Cancel Booking", 
                                 font=("Times New Roman",13), 
                                 activebackground="#F3A3FD", 
                                 command=self.cancel_booking)
     self.cancel_book.grid(row=1, column=3)

#=========================== Log out button ==========================================
     self.log_out= tk.Button(self.wel_frame, 
                            text="Log Out", 
                            font=("Times New Roman",13),
                              activebackground="#F3A3FD", 
                              command=self.Log_out)
     self.log_out.grid(row=1, column=4)
     
#===================== Pages frame that contains the forms, treeview(display) and profile =================
     self.pages=tk.Frame(self, bg="")
     self.pages.grid(row=1, column=0,)
    

# ================= Clears previous page ==========================
  def clear_page(self):
    for widget in self.pages.winfo_children():
        widget.destroy() 
         
# =========================== Make booking frame and page ==================================================== 
  def make_booking(self):
       self.clear_page()

       self.booking_frame= tk.Frame(self.pages, padx=120, pady=5)
       self.booking_lb= tk.Label(self.booking_frame,
                                          text="Make a Booking",
                                          font=("Times New Roman",12))
       self.booking_lb.grid(row=3, column=1,padx=20, pady=5)
     
#====================== Pickup location label and entry =============================================== 
       self.pickup_locat= tk.Label(self.booking_frame,
                                            text="Pickup Location:")
       self.pickup_locat.grid(row=5, column=0)
       self.pickup_ent= tk.Entry(self.booking_frame)
       self.pickup_ent.grid(row=5, column=1,padx=6, pady=5,sticky="ew")

#======================== Dropoff location label and entry =========================================== 
       self.dropoff_locat= tk.Label(self.booking_frame,
                                             text="Dropoff Location:")
       self.dropoff_locat.grid(row=6, column=0)
       self.dropoff_ent= tk.Entry(self.booking_frame)
       self.dropoff_ent.grid(row=6, column=1,padx=6, pady=5,sticky="ew" )

#================================== Date label and entry==============================================
       self.pickup_date= tk.Label(self.booking_frame, text="Pickup Date (DD-MM-YYYY)")
       self.pickup_date.grid(row=7, column=0)
       self.pickupD_ent= tk.Entry(self.booking_frame)
       self.pickupD_ent.grid(row=7, column=1, padx=6, pady=5, sticky="ew")

# ========================== Pickup time label and entry ==============================================
       self.pickup_time= tk.Label(self.booking_frame,
                                           text="Pickup Time (HH-MM)")
       self.pickup_time.grid(row=8, column=0)
       self.pickupT_ent= tk.Entry(self.booking_frame)
       self.pickupT_ent.grid(row=8, column=1, padx=6, pady=5,sticky="ew")

#======================= Confirmation button =========================================================== 
       self.confirm_btn= tk.Button(self.booking_frame,
                                            text="Confirm",
                                            font=("Times New Roman",12), 
                                            activebackground="#F3A3FD",
                                            command=self.booking_trip)
       self.confirm_btn.grid(row=10, column=1)

       self.booking_frame.grid()

  def booking_trip(self):
     pickup_location = self.pickup_ent.get()
     dropoff_location= self.dropoff_ent.get()
     pickup_date= self.pickupD_ent.get()
     pickup_time= self.pickupT_ent.get()

     result= Book_a_trip(self.user_id,pickup_location,dropoff_location,pickup_date,pickup_time)

     if result == True:
        messagebox.showwarning("Confirm","Ready to confirm?")

        self.pickup_ent.delete(0,tk.END)
        self.dropoff_ent.delete(0,tk.END)
        self.pickupD_ent.delete(0, tk.END)
        self.pickupT_ent.delete(0, tk.END)

     else:
        messagebox.showerror("Error","Check all fields")



     
  def view_booking(self):
    self.clear_page()
             
    self.viewB_frame= tk.Frame(self.pages, padx=12,pady=5)
    self.viewB_frame.grid()

    self.viewB_label= tk.Label(self.viewB_frame,
                                        text="View Booking",
                                        font=("Times New Roman",12))
    self.viewB_label.grid(row=2, column=1, padx=20, pady=5)

    self.display= ttk.Treeview(self.viewB_frame, columns='column', show="headings")
    self.display.grid(row=3, column=1, padx=3, pady=3)
    self.display['column']= ("Booking ID", "User ID", "Driver ID", "Pickup Location", "Dropoff Location", "Pickup Date","Pickup Time", "Booking Fare","Booking Status")
    self.display.column("#0", anchor="w")
    self.display.column("Booking ID", width=70, anchor= "w")
    self.display.column("User ID", width=70, anchor="w")
    self.display.column("Driver ID", width=70,anchor="w")
    self.display.column("Pickup Location", width=100, anchor="w")
    self.display.column("Dropoff Location",width=100,anchor="w")
    self.display.column("Pickup Date",width= 100,anchor="w")
    self.display.column("Pickup Time", width=100, anchor="w")     
    self.display.column("Booking Fare", width= 90, anchor="w")
    self.display.column("Booking Status", width=100, anchor="w")
    

    self.display.heading("#0", text="")
    self.display.heading("Booking ID", text="Booking ID")
    self.display.heading("User ID", text="User ID")
    self.display.heading("Driver ID", text="Driver ID")
    self.display.heading("Pickup Location", text="Pickup Location")
    self.display.heading("Dropoff Location", text="Dropoff Location")
    self.display.heading("Pickup Date", text="Pickup Date")
    self.display.heading("Pickup Time", text="Pickup Time")
    self.display.heading("Booking Fare", text="Booking Fare")
    self.display.heading("Booking Status", text="Booking Status")


 
    result= customer_bookingv(self.user_id)
     
     
    for row in result:
      self.display.insert("","end", values=row)


  def cancel_booking(self):
     self.clear_page()

     self.cancel_frame= tk.Frame(self.pages, padx=5, pady=5)
     self.cancel_frame.grid()

     self.cancel_label= tk.Label(self.cancel_frame, 
                                 text="Cancel Booking", 
                                 font=("Times New Roman",12))
     self.cancel_label.grid(row=2, column=1, padx=2, pady=2)

     self.cancel_display= ttk.Treeview(self.cancel_frame, columns='column', show="headings")
     self.cancel_display.grid(row=3, column=1, padx=3, pady=3)
     self.cancel_display['column']= ('Booking ID', 'User ID', 'Driver ID', 'Pickup Location', 'Dropoff Location', 'Pickup Date','Pickup Time','Booking Fare', 'Booking Status')

     self.cancel_display.column("#0", anchor= "w")
     self.cancel_display.column("Booking ID", width=70, anchor="w")
     self.cancel_display.column("User ID", width=70, anchor="w")
     self.cancel_display.column("Driver ID", width=70, anchor="w")
     self.cancel_display.column("Pickup Location", width=100, anchor="w")
     self.cancel_display.column("Dropoff Location", width=100, anchor="w")
     self.cancel_display.column("Pickup Date", width=100, anchor="w")
     self.cancel_display.column("Pickup Time", width=100, anchor="w")
     self.cancel_display.column("Booking Fare", width=90, anchor="w")
     self.cancel_display.column("Booking Status", width=100, anchor="w")
     

     self.cancel_display.heading("#0", text="")
     self.cancel_display.heading("Booking ID", text="Booking ID")
     self.cancel_display.heading("User ID", text= "User ID")
     self.cancel_display.heading("Driver ID", text="Driver ID" )
     self.cancel_display.heading("Pickup Location", text="Pickup Location")
     self.cancel_display.heading("Dropoff Location", text="Dropoff Location")
     self.cancel_display.heading("Pickup Date", text="Pickup Date")
     self.cancel_display.heading("Pickup Time", text="Pickup Time")
     self.cancel_display.heading("Booking Fare", text="Booking Fare")
     self.cancel_display.heading("Booking Status", text="Booking Status")


     self.cancel_btn= tk.Button(self.cancel_frame, 
                                     text="Cancel Booking",
                                     font=("Times New Roman",12),
                                     activebackground="#F3A3FD",
                                     command=self.cancel_b)
     self.cancel_btn.grid(row=6,column=1, padx=5, pady=5)
     
  
     result=cancel_bookingv(self.user_id)
     for row in result:
        self.cancel_display.insert('','end',values=row)
     

  def cancel_b(self):
   selected= self.cancel_display.selection()
   if not selected: 
      messagebox.showerror("Error", "Please select booking to cancel")
      return 
   selected_b=self.cancel_display.item(selected[0])
   booking_id= selected_b['values'][0]

   result= customer_cancel(booking_id)
   if result:
      messagebox.showinfo("Cancel?","Cancelled Successfully")
   else:
      messagebox.showerror("Error","Error occurred please try again")
      

 
  def Log_out(self):
     self.destroy()
     self.app.deiconify()
    