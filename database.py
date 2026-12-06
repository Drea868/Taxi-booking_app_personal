import sqlite3

def connection():
 conn= sqlite3.connect("Database.db")
 conn.execute("PRAGMA foreign_keys= ON")
 return conn



def tables():
    conn= connection()
    cursor= conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
    user_id     INTEGER PRIMARY KEY,
    full_name    TEXT NOT NULL,
    email        TEXT NOT NULL UNIQUE,
    phone_number TEXT NOT NULL,
    username     TEXT NOT NULL UNIQUE,
    password     TEXT NOT NULL,
    address      TEXT NOT NULL,
    role         TEXT NOT NULL

        )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS drivers(
    user_id          INTEGER NOT NULL,
    driver_id        INTEGER PRIMARY KEY,
    license_plate    TEXT NOT NULL UNIQUE,
    vehicle_model    TEXT NOT NULL,
    vehicle_colour   TEXT NOT NULL,
    driver_status    TEXT NOT NULL DEFAULT 'Available'
                    CHECK (driver_status IN ('Available', 'Assigned')),

    FOREIGN KEY (user_id) REFERENCES users (user_ID)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings(
    booking_id 	      INTEGER PRIMARY KEY,
    user_id           INTEGER NOT NULL,
    driver_id          INTEGER,
    pickup_location   TEXT NOT NULL,
    dropoff_location  TEXT NOT NULL,
    pickup_date       TEXT NOT NULL,
    pickup_time       TEXT NOT NULL,
    booking_fare      REAL,
    booking_status    TEXT NOT NULL DEFAULT 'requested'
                    CHECK (booking_status IN ('requested', 'completed', 'cancelled')),

    FOREIGN KEY (user_id) REFERENCES users (user_id),
    FOREIGN KEY (driver_id) REFERENCES drivers (driver_id)
    )
    """)

    #================================ TEST DATA ==================================================
    #cursor.execute("""
    #INSERT INTO users(full_name, email, phone_number, username, password, address, role)
   # VALUES
   # ('Stuart Pot','stuart_2d@gmail.com','123-000','stuart_2D', '12345', 'Plastic Beach', 'Customer'),
   # ('Tezzy Robinson', 'tezzy_robin@gmail.com', '245-0980','TZ_rob','49672', 'Rosemary Street', 'Admin'),
   # ('Peter Pan', 'Peter_pan1@gmail.com', '345-8906', 'peterplostb', '14529', 'Neverland island', 'Driver'),
   # ('Rigby Racoon', 'trashboat@gmail.com', '456-6758','Rigby_yo', '67892', 'The Park', 'Driver'),
    #('Mordecai Bluejay', 'Morde_blue@yahoo.com', '465-9208', 'Bluejay-guy', '16829', 'The Park', 'Driver')

   # """)

   # cursor.execute("""
   # INSERT INTO drivers(user_id,license_plate, vehicle_model,vehicle_colour, driver_status)
   # VALUES
   # (3, 'HDC 1627', 'Toyota RAV4', 'Green', 'Available'),
   # (4, 'HAR 8901', 'Nissan Rogue', 'Red', 'Available'),
   # (5, 'HIJ 6713', 'Toyota Corolla', 'White', 'Available')
    #""")
    conn.commit()
    conn.close()


