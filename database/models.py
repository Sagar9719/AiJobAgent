import sqlite3

DB_NAME = "leads.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS leads
                   (
                       id
                       INTEGER
                       PRIMARY
                       KEY
                       AUTOINCREMENT,
                       title
                       TEXT,
                       link
                       TEXT
                       UNIQUE,
                       description
                       TEXT,
                       score
                       INTEGER
                   )
                   """)

    conn.commit()
    conn.close()


def save_lead(job):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute("""
                       INSERT INTO leads (title, link, description, score)
                       VALUES (?, ?, ?, ?)
                       """, (job["title"], job["link"], job["description"], job["score"]))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()
