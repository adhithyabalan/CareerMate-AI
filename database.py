import sqlite3
import os
import bcrypt
import streamlit as st

import psycopg2
from psycopg2.extras import RealDictCursor


DB_NAME = "careermate.db"


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

def get_database_url():

    # Check environment variable
    url = os.getenv("DATABASE_URL")

    # Check Streamlit secrets
    if not url:
        try:
            url = st.secrets.get("DATABASE_URL")
        except Exception:
            url = None

    return url


def get_connection():

    database_url = get_database_url()

    # CLOUD DATABASE
    if database_url:

        return psycopg2.connect(
            database_url,
            sslmode="require"
        )

    # LOCAL DATABASE
    conn = sqlite3.connect(DB_NAME)

    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def is_postgres(conn):

    return isinstance(conn, psycopg2.extensions.connection)


def execute_query(cursor, conn, query, params=()):

    if is_postgres(conn):

        query = query.replace("?", "%s")

    cursor.execute(query, params)


# ==========================================
# CREATE DATABASE TABLES
# ==========================================

def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    if is_postgres(conn):

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                full_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS resume_history (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL REFERENCES users(id),
                resume_name TEXT NOT NULL,
                resume_score INTEGER NOT NULL,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL REFERENCES users(id),
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

    else:

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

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


# ==========================================
# USER REGISTRATION
# ==========================================

def register_user(full_name, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    try:

        execute_query(
            cursor,
            conn,
            """
            INSERT INTO users (full_name, email, password)
            VALUES (?, ?, ?)
            """,
            (
                full_name.strip(),
                email.lower().strip(),
                hashed_password
            )
        )

        conn.commit()

        return True

    except Exception as error:

        conn.rollback()

        if (
            isinstance(error, sqlite3.IntegrityError)
            or getattr(error, "pgcode", None) == "23505"
        ):
            return False

        raise

    finally:

        conn.close()


# ==========================================
# USER LOGIN
# ==========================================


def login_user(email, password):

    conn = get_connection()

    try:

        if is_postgres(conn):
            cursor = conn.cursor(cursor_factory=RealDictCursor)
        else:
            cursor = conn.cursor()

        execute_query(
            cursor,
            conn,
            """
            SELECT id, full_name, email, password
            FROM users
            WHERE email = ?
            """,
            (email.lower().strip(),)
        )

        user = cursor.fetchone()

        if not user:
            return None

        if is_postgres(conn):
            user_id = user["id"]
            full_name = user["full_name"]
            user_email = user["email"]
            stored_password = user["password"]

        else:
            user_id, full_name, user_email, stored_password = user

        if bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password.encode("utf-8")
        ):

            return user_id, full_name, user_email

        return None

    finally:
        conn.close()



# ==========================================
# RESUME HISTORY
# ==========================================

def save_resume_history(user_id, resume_name, resume_score):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        execute_query(
            cursor,
            conn,
            """
            INSERT INTO resume_history
            (user_id, resume_name, resume_score)
            VALUES (?, ?, ?)
            """,
            (user_id, resume_name, resume_score)
        )

        conn.commit()

    finally:

        conn.close()


def get_resume_history(user_id):

    conn = get_connection()

    if is_postgres(conn):

        cursor = conn.cursor(cursor_factory=RealDictCursor)

    else:

        cursor = conn.cursor()

    try:

        execute_query(
            cursor,
            conn,
            """
            SELECT resume_name, resume_score, analysis_date
            FROM resume_history
            WHERE user_id = ?
            ORDER BY id DESC
            """,
            (user_id,)
        )

        records = cursor.fetchall()

        if is_postgres(conn):

            return [
                (
                    row["resume_name"],
                    row["resume_score"],
                    row["analysis_date"]
                )
                for row in records
            ]

        return records

    finally:

        conn.close()


# ==========================================
# CAREER COACH CHAT HISTORY
# ==========================================

def save_chat_message(user_id, role, message):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        execute_query(
            cursor,
            conn,
            """
            INSERT INTO chat_history
            (user_id, role, message)
            VALUES (?, ?, ?)
            """,
            (user_id, role, message)
        )

        conn.commit()

    finally:

        conn.close()


def get_chat_history(user_id):

    conn = get_connection()

    if is_postgres(conn):

        cursor = conn.cursor(cursor_factory=RealDictCursor)

    else:

        cursor = conn.cursor()

    try:

        execute_query(
            cursor,
            conn,
            """
            SELECT role, message, created_at
            FROM chat_history
            WHERE user_id = ?
            ORDER BY id ASC
            """,
            (user_id,)
        )

        records = cursor.fetchall()

        if is_postgres(conn):

            return [
                (
                    row["role"],
                    row["message"],
                    row["created_at"]
                )
                for row in records
            ]

        return records

    finally:

        conn.close()


def clear_chat_history(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        execute_query(
            cursor,
            conn,
            """
            DELETE FROM chat_history
            WHERE user_id = ?
            """,
            (user_id,)
        )

        conn.commit()

    finally:

        conn.close()