import sqlite3
import bcrypt

DB_NAME = "careermate.db"


def create_database():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resume_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        resume_name TEXT NOT NULL,
        resume_score INTEGER NOT NULL,
        analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
""")
    cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    role TEXT NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")
    conn.commit()
    conn.close()


def register_user(full_name, email, password):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    try:

        cursor.execute("""
            INSERT INTO users (full_name, email, password)
            VALUES (?, ?, ?)
        """, (
            full_name,
            email.lower().strip(),
            hashed_password.decode("utf-8")
        ))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def login_user(email, password):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, full_name, email, password
        FROM users
        WHERE email = ?
    """, (email.lower().strip(),))

    user = cursor.fetchone()
    conn.close()

    if user:

        stored_password = user[3].encode("utf-8")

        if bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password
        ):

            return user[:3]

    return None
def save_resume_history(user_id, resume_name, resume_score):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO resume_history
        (user_id, resume_name, resume_score)
        VALUES (?, ?, ?)
    """, (user_id, resume_name, resume_score))

    conn.commit()
    conn.close()


def get_resume_history(user_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT resume_name, resume_score, analysis_date
        FROM resume_history
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))

    records = cursor.fetchall()

    conn.close()

    return records
# ==========================================
# CAREER COACH CHAT HISTORY
# ==========================================

def save_chat_message(user_id, role, message):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chat_history
        (user_id, role, message)
        VALUES (?, ?, ?)
    """, (user_id, role, message))

    conn.commit()
    conn.close()


def get_chat_history(user_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT role, message, created_at
        FROM chat_history
        WHERE user_id = ?
        ORDER BY id ASC
    """, (user_id,))

    records = cursor.fetchall()

    conn.close()

    return records


def clear_chat_history(user_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM chat_history
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()