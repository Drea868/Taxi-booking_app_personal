# customer login and registration page 
import tkinter as tk
from tkinter import messagebox
from customer_dashboard import Customer_page
from functions import registration, login_customer

class Customer_log(tk.Toplevel):
      def __init__(self,app):
        super().__init__(app)

        self.app = app
        self.title("Customer Login")
        self.geometry("300x400")
        self.config(bg="#FDFD96")
        self.Label= tk.Label(self,text="Login",
                             font=("Times New Roman",13),
                             bg= "#FDFD96")#Label for the login at the top of the screen
        self.Label.grid(row=0, column=1, padx=5, pady=9)
        self.login_page()
        self.register()
# ==============Login============================================
# =============== Allows users to input their username and password =====
      def login_page(self):
       # Allows user to input their username
        self.User_label= tk.Label(self, 
                                  text="Username:", 
                                  bg= "#FDFD96")
        self.User_label.grid(row=1, column=0, padx=2, pady=2)
        self.User_ent= tk.Entry(self)
        self.User_ent.grid(row=1, column=1, padx=2, pady=2)

        #Allows user to input their password 
        self.password_label= tk.Label(self, 
                                      text="Password:", 
                                      bg= "#FDFD96")
        self.password_label.grid(row=2, column=0, padx=2, pady=2)
        self.pass_entry= tk.Entry(self, show="*")
        self.pass_entry.grid(row=2, column=1, padx=2, pady=2)  
       

        #button to login to taxi booking system 
        self.log_btn= tk.Button(self,text="Login", 
                                activebackground="#F3A3FD",
                                command= self.customer_logged
                                )
        self.log_btn.grid(row=3, column=1, padx=5, pady=5)

      def customer_logged(self):
          username = self.User_ent.get()
          password = self.pass_entry.get()

          result = login_customer(username, password)
          if result:
              messagebox.showinfo("Welcome ", "Welcome to TB-Time")
              

              self.destroy()
              self.app.withdraw()
              Customer_page(self.app,result)

          else:
              messagebox.showerror("Error", "Please check username and password")


#============= Allows customer to register =======================
      def register(self): 
          self.reg_lab= tk.Label(self,
                    text="Register Here",
                    font=("Times New Roman",13),
                      bg= "#FDFD96")
          self.reg_lab.grid(row=6, column=1,padx=5,pady=9)

          self.reg_user= tk.Label(self,
                            text=" Full Name:", 
                            bg= "#FDFD96")
          self.reg_user.grid(row=7, column=0, padx=2, pady=2)

          self.reg_ent= tk.Entry(self)
          self.reg_ent.grid(row=7, column=1,padx=2, pady=2)

            #register email label and entry
          self.reg_email= tk.Label(self,
                        text="Email:", 
                        bg= "#FDFD96")
          self.reg_email.grid(row=8, column=0, padx=2, pady=2)

          self.email_reg= tk.Entry(self)
          self.email_reg.grid(row=8, column=1, padx=2, pady=2)

        #register phone number label and entry
          self.reg_phone= tk.Label(self,
                        text="Phone Number:",
                          bg= "#FDFD96")
          self.reg_phone.grid(row=9, column=0, padx=2, pady=2)

          self.phone_ent= tk.Entry(self)
          self.phone_ent.grid(row=9, column=1, padx=2, pady=2)

        #register address label and entry 
          self.reg_address= tk.Label(self,
                text="Address:",
                  bg= "#FDFD96")
          self.reg_address.grid(row=10, column=0, padx=2, pady=2)

          self.address_ent= tk.Entry(self)
          self.address_ent.grid(row=10, column=1, padx=2, pady=2)

        #register username label and entry 
          self.reg_username= tk.Label(self,
                        text="Username:",
                          bg= "#FDFD96")
          self.reg_username.grid(row=11, column=0, padx=2, pady=2)

          self.user_ent= tk.Entry(self)
          self.user_ent.grid(row=11, column=1, padx=2, pady=2)

        #register password label and entry
          self.reg_pass= tk.Label(self,
                        text="Password:", 
                        bg= "#FDFD96")
          self.reg_pass.grid(row=12, column=0, padx=2, pady=2)

          self.pass_ent= tk.Entry(self, show="*")
          self.pass_ent.grid(row=12, column=1, padx=2, pady=2)

        #registration button 
          self.reg_btn= tk.Button(self, 
                        activebackground="#F3A3FD",
                        text="Register",
                        command= self.register_customer)
          self.reg_btn.grid(row=13, column=1, padx=2, pady=2)

# =============== Back components =================================        
          self.back_log=tk.Button(self, text="<- Back",
                                          activebackground="#F3A3FD",
                                           command=self.back_log)
          self.back_log.grid(row=14, column=1, padx=3, pady=3)
          
      def back_log(self):
          #print("Customer exit works")
          self.destroy()
          self.app.deiconify()

      def register_customer(self):
          full_name = self.reg_ent.get()
          email = self.email_reg.get()
          phone_number= self.phone_ent.get()
          address = self.address_ent.get()
          username= self.user_ent.get()
          password= self.pass_ent.get()

          result= registration(full_name, email, phone_number, username, password, address)

          if result == True:
              messagebox.showinfo("Register", "User Registered ")

              self.reg_ent.delete(0,tk.END)
              self.email_reg.delete(0,tk.END)
              self.phone_ent.delete(0, tk.END)
              self.address_ent.delete(0, tk.END)
              self.user_ent.delete(0,tk.END)
              self.pass_ent.delete(0,tk.END)
              
          else:
              messagebox.showerror("Error", "Please check all fields")

          
 

      
        

        
       
        
         
       

       

        