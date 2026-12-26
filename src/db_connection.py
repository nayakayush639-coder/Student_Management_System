import mysql.connector

def get_connection():

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="sms_user",
            password="JMAS@JMAS14256",
            database="BCA_DATABASE"
        )

        return connection

    except mysql.connector.Error as error:
        print("Database Connection Failed:", error)
        return None