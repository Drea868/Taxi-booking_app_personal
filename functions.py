import sqlite3
from database import connection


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
      return "Error occurred please check username and password"
   cursor.execute("SELECT * FROM users WHERE username=? AND password=? AND role=?", (username, password, role))
   user= cursor.fetchone()

   conn.close()
   if user:
      return True
   else:
      return False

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

def customer_bookingv(user_id):
   conn = connection()
   cursor= conn.cursor()
   cursor.execute("SELECT booking_id, driver_id,pickup_location,dropoff_location,pickup_date,pickup_time,booking_fare,booking_status FROM bookings WHERE user_id=?",
                  (user_id,))

   history= cursor.fetchall()

   conn.close()
   return history
