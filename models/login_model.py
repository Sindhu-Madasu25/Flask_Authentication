from config import get_db_connection

def get_user_by_username(username):
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor(dictionary=True, buffered=True)

    cursor.execute(
        "SELECT * FROM login WHERE username = %s",
        (username,)
    )
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user
