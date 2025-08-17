import mysql.connector
from mysql.connector import errorcode

# Database connection details
DB_HOST = 'localhost'
DB_USER = 'your_username'  # Replace with your MySQL username
DB_PASSWORD = 'your_password'  # Replace with your MySQL password
DATABASE_NAME = 'alx_book_store'

def create_database():
    """
    Connects to the MySQL server and creates the specified database.
    """
    connection = None
    cursor = None
    try:
        # Establish connection to the MySQL server
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cursor = connection.cursor()

        # Execute the SQL command to create the database if it doesn't exist
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME}")

        print(f"Database '{DATABASE_NAME}' created successfully!")

    except mysql.connector.Error as err:
        # Handle specific connection errors
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Error: Access denied. Please check your username and password.")
        else:
            print(f"An error occurred: {err}")
    finally:
        # Ensure the cursor and connection are closed
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            print("MySQL connection is closed.")

if __name__ == '__main__':
    create_database()