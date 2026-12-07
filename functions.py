import sqlite3
from database import connection

#-----------------------------------------------------------------------------------------------------------------------
#                                         REGISTRATION FUNCTION                                                         
#                                             customer only
#-----------------------------------------------------------------------------------------------------------------------

# ============================= Registration Function allows user to register (only customers can register)=============
def registration(full_name, email,phone_number, username,password,address ):
    conn= connection()
    cursor= conn.cursor()
    role ="Customer"

    if not full_name or not email or not phone_number or not username or not password or not address:
       conn.close() # checks if each field is filled
       return "Registration failed please enter in all fields"
    try:
      cursor.execute(""" INSERT INTO users(full_name, email, phone_number, username, password, address, role) 
      VALUES(?,?,?,?,?,?,?)""", (full_name,email,phone_number,username,password,address,role)) # inserts the information into the database
      conn.commit()
      return True 
    except sqlite3.IntegrityError as e:
       print("registration error",e)
       return False
    finally:
       conn.close()

#------------------------------------------------------------------------------------------------------------------------------
#                                         LOGIN FUNCTIONS
#------------------------------------------------------------------------------------------------------------------------------

#============================= Customer Login (verification for username and password also checks that role is customer)=======
def login_customer(username, password):
   conn= connection()
   cursor= conn.cursor()
   role= 'Customer'

   if not username or not password: # checks username and password
      conn.close()
      return" Error occurred please check username and password"

   cursor.execute("SELECT * FROM users WHERE username=? AND password=? AND role=?", (username, password, role)) # gets the existing user from database
   user = cursor.fetchone()
   conn.close()
   if user:
      return user[0]
   else:
      return False
   
# ================================== Admin Login (verification for username and password where and checks if their admin)==
def login_admin(username, password):
   conn = connection()
   cursor = conn.cursor()
   role = 'Admin'

   if not username or not password:
      conn.close()
      return "Error occurred please check username and password "
   
   cursor.execute("SELECT * FROM users WHERE username=? AND password=? AND role=?", (username, password, role))
   user= cursor.fetchone()

   conn.close()
   if user: 
      return True 
   else:
    return False
   
#======================= Driver Login (verification) ===========================================
def login_driver(username, password):
   conn= connection()
   cursor = conn.cursor()
   role = 'Driver'

   if not username or not password:
      conn.close()
      return False
   
   cursor.execute("SELECT * FROM users WHERE username=? AND password=? AND role=?", (username, password, role))
   user= cursor.fetchone()

   if user:
      cursor.execute("SELECT driver_id FROM drivers WHERE user_id=?",
                     (user[0],))
      driver= cursor.fetchone()

      conn.close()
      if driver:
         return driver[0]
      return False
   conn.close()
   return False

#------------------------------------------------------------------------------------------------------------------------------
#                                         CUSTOMER FUNCTIONS
#------------------------------------------------------------------------------------------------------------------------------

#================================ Booking a trip for customer===========================

def Book_a_trip(user_id,pickup_location, dropoff_location, pickup_date, pickup_time):
    conn= connection()
    cursor= conn.cursor()

    if not pickup_location or not dropoff_location or not pickup_date or not pickup_time:
       conn.close()
       return "Enter in all fields"
    try:
       cursor.execute("""INSERT INTO bookings(user_id,pickup_location, dropoff_location, pickup_date, pickup_time)
       VALUES(?,?,?,?,?)""",(user_id,pickup_location,dropoff_location,pickup_date,pickup_time))
       conn.commit()
       return True
    except Exception as e:
       print("Booking failed", e)
       return False
    finally:
       conn.close()

#=============================== Customer sees their booking through this function (bookingv- booking view)===========================
def customer_bookingv(user_id):
   conn = connection()
   cursor= conn.cursor()
   cursor.execute("SELECT booking_id,user_id, driver_id,pickup_location,dropoff_location,pickup_date,pickup_time,booking_fare,booking_status FROM bookings WHERE user_id=? ",
                  (user_id,))

   result= cursor.fetchall()

   conn.close()
   return result

#============================================ Customer can cancel their booking here (updates the requested status to cancelled)=========================================
def customer_cancel(booking_id):
   conn= connection()
   cursor= conn.cursor()
   cursor.execute("UPDATE bookings SET booking_status=? WHERE booking_id=?",
                  ('cancelled',booking_id))
   if cursor.rowcount > 0:
    conn.commit()
    conn.close()
    return True
   else:
      conn.close()
      return False

#=========================================== Customer sees the bookings where statut is requested where they can select it and cancel==================   
def cancel_bookingv(user_id): # targets the user that entered 
   conn = connection()
   cursor= conn.cursor()
   cursor.execute("SELECT booking_id,user_id,driver_id,pickup_location,dropoff_location,pickup_date, pickup_time,booking_fare,booking_status FROM bookings WHERE booking_status=? AND user_id=?",
                  ('requested',user_id))
   result= cursor.fetchall() 
   conn.close()
   return result


#-----------------------------------------------------------------------------------------------------------------------------------------------
#                                                            ADMIN FUNCTIONS
#-----------------------------------------------------------------------------------------------------------------------------------------------

#========================================= Admin sees all the bookings and its udpdates=====================================================
def manage_b():
   conn= connection()
   cursor = conn.cursor()
   cursor.execute("SELECT booking_id,user_id,driver_id,pickup_location,dropoff_location,pickup_date,pickup_time,booking_fare,booking_status FROM bookings ",)
   result= cursor.fetchall()
   conn.close()
   return result

#============================= Shows the admin which user has requested a trip====================================================
def assign_driver():
   conn= connection()
   cursor= conn.cursor()
   cursor.execute("SELECT booking_id,user_id,pickup_location,dropoff_location,pickup_date,pickup_time,booking_fare,booking_status FROM bookings WHERE booking_status=?",
                  ('requested',))
   result= cursor.fetchall()
   conn.close()
   return result

#============================================= Shows the drivers to the admin=================================================
def driver_assigned():
   conn= connection()
   cursor= conn.cursor()
   cursor.execute("SELECT user_id,driver_id,license_plate,vehicle_model, vehicle_colour,driver_status FROM drivers")
   result= cursor.fetchall()
   conn.close()
   return result

#============================================ Allows admin to choose available driver and update the status to database=========================
def driver_assignment(booking_id,driver_id):
   conn= connection()
   cursor= conn.cursor()
   cursor.execute("SELECT driver_status FROM drivers WHERE driver_id=?",
                  (driver_id,))
   result= cursor.fetchone()
   print("driver status", result)
   if not result or result[0]!= 'Available':
      conn.close()
      return False
   
   cursor.execute("UPDATE bookings SET driver_id=? WHERE booking_id=? AND booking_status=?", 
                  (driver_id, booking_id, 'requested'))
   
   if cursor.rowcount > 0:
      cursor.execute("UPDATE drivers SET driver_status=? WHERE driver_id=?",
                     ('Assigned',driver_id))
      conn.commit()
      conn.close()
      return True
   conn.close()
   return False

#----------------------------------------------------------------------------------------------------------------------
#                                            DRIVER FUNCTIONS 
#--------------------------------------------------------------------------------------------------------------------- 

#================================= Allows drivers to see their assigned booking=========================================
def driver_view(driver_id):
   conn= connection()
   cursor= conn.cursor()

   cursor.execute("SELECT booking_id,user_id,driver_id,pickup_location,dropoff_location,pickup_date,pickup_time,booking_fare,booking_status FROM bookings WHERE driver_id=?",
                  (driver_id,))
   result= cursor.fetchall()
   conn.close()
   return result

#================================ Updates the bookings status to complete once driver clicks button=======================
def update_status(booking_id,driver_id):
   conn= connection()
   cursor= conn.cursor()

   cursor.execute("UPDATE bookings SET booking_status=? WHERE booking_id=? AND driver_id=? ",
                  ('completed',booking_id,driver_id))
   if cursor.rowcount > 0:
    cursor.execute("UPDATE drivers SET driver_status=? WHERE driver_id=?",
                   ('Available',driver_id))
    conn.commit()
    conn.close()
    return True
   else:
      conn.close()
      return False
   
#====================== Inserts a booking fee for the customer to see once driver enters fare=====================
def booking_fee(booking_id,booking_fare):
   conn= connection()
   cursor= conn.cursor()
   
   if not booking_fare:
      conn.close()
      return False
   try: 
      cursor.execute("UPDATE bookings SET booking_fare=? WHERE booking_id=?",(booking_fare,booking_id))
      result= cursor.rowcount > 0
      conn.commit()
      return result

   except Exception as e:
      print("Fare entrence failed",e)
      return False
   finally:
      conn.close()