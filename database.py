import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = db.cursor()

print("✅ Database Connected Successfully")

# ---------- Helper Functions ----------

def save_chat(role, message):
    sql = """
    INSERT INTO chat_history(user_id, role, message)
    VALUES(%s, %s, %s)
    """

    cursor.execute(sql, (1, role, message))
    db.commit()

def get_chat_history():
    cursor.execute("SELECT role, message FROM chat_history ORDER BY id")
    return cursor.fetchall()

def load_chat_history():
    cursor.execute("""
        SELECT role, message
        FROM chat_history
        ORDER BY id
    """)
    return cursor.fetchall()