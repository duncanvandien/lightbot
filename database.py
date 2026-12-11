
import mysql.connector


def connect_db():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="microbot_db"
    )

    return connection


# Een meting opslaan
def save_sensor_data(motion, light):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO sensor_data (motion, light)
        VALUES (%s, %s)
    """, (motion, light))

    connection.commit()

    cursor.close()
    connection.close()


# Alle metingen ophalen
def get_sensor_data():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM sensor_data
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data


# Instellingen opslaan
def save_settings(motion, light, interval):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE settings
        SET motion_enabled = %s,
            light_enabled = %s,
            interval_seconds = %s
        WHERE id = 1
    """, (motion, light, interval))

    connection.commit()

    cursor.close()
    connection.close()


# Instellingen ophalen
def get_settings():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM settings
        WHERE id = 1
    """)

    settings = cursor.fetchone()

    cursor.close()
    connection.close()

    return settings
