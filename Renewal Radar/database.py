import sqlite3

DB_NAME = "renewals.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS renewals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        purchase_date TEXT NOT NULL,
        expiry_date TEXT NOT NULL,
        reminder_days INTEGER,
        status TEXT DEFAULT 'active',
        notes TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_renewal(name, category, purchase_date, expiry_date, reminder_days, notes):
    with get_connection() as conn:
        conn.execute(
            """
    INSERT INTO renewals (name, category, purchase_date, expiry_date, reminder_days, notes)
    VALUES (?,?,?,?,?,?)
    """,
            (name, category, purchase_date, expiry_date, reminder_days, notes),
        )


def get_renewal(id):
    with get_connection() as conn:
        cursor = conn.execute(
            """
        SELECT * FROM renewals WHERE id = ?
        """,
            (id,),
        )
        renewal = cursor.fetchone()
        return renewal


def list_renewals():
    with get_connection() as conn:
        cursor = conn.execute("""
        SELECT * FROM renewals ORDER BY expiry_date ASC
        """)

        rows = cursor.fetchall()
        return rows


def print_rows(rows):
    with get_connection() as conn:
        cursor = conn.execute("""
        SELECT * FROM renewals ORDER BY expiry_date ASC
        """)

        rows = cursor.fetchall()

        for row in rows:
            print(row)


def renew_item(id, new_expiry_date):
    with get_connection() as conn:
        conn.execute(
            """
        UPDATE renewals 
        SET expiry_date = ?,
            status = 'active'
        WHERE id = ?
        """,
            (new_expiry_date, id),
        )


def cancel(id):
    with get_connection() as conn:
        conn.execute(
            """
        UPDATE renewals 
        SET status = 'cancelled'
        WHERE id = ?
        """,
            (id,),
        )


def delete_item(id):
    with get_connection() as conn:
        conn.execute(
            """
        DELETE FROM renewals WHERE id = ?
        """,
            (id,),
        )
