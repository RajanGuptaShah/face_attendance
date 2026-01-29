from datetime import datetime
from database import connect

def process_attendance(user_id):

    today = datetime.now().strftime("%Y-%m-%d")
    now = datetime.now().strftime("%H:%M:%S")

    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, punch_in, punch_out
        FROM attendance
        WHERE user_id = ? AND date = ?
    """, (user_id, today))

    row = cur.fetchone()

    if row is None:
        cur.execute("""
            INSERT INTO attendance (user_id, date, punch_in, punch_out)
            VALUES (?, ?, ?, NULL)
        """, (user_id, today, now))

        status = "PUNCH IN"

    elif row[2] is None:
        cur.execute("""
            UPDATE attendance
            SET punch_out = ?
            WHERE id = ?
        """, (now, row[0]))

        status = "PUNCH OUT"

    else:
        status = "ALREADY MARKED"

    conn.commit()
    conn.close()

    return status
