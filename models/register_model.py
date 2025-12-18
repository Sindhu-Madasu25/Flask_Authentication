from config import get_db_connection

def insert_user(data, hashed_password):
    conn = get_db_connection()
    if conn is None:
        return False, "Database connection failed"

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO registration
        (first_name, last_name, dob, email, phone_number, gender, address)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        data["first_name"],
        data["last_name"],
        data["dob"],
        data["email"],
        data["phone_number"],
        data["gender"],
        data["address"]
    ))

    cursor.execute("""
        INSERT INTO login (username, password)
        VALUES (%s, %s)
    """, (data["email"], hashed_password))

    conn.commit()
    cursor.close()
    conn.close()

    return True, "Registration successful"
