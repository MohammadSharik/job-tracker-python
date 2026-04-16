import sqlite3

def create_connection():
    conn = sqlite3.connect("jobs.db")
    return conn

def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_name TEXT,
        role TEXT,
        status TEXT,
        applied_date TEXT,
        hr_email TEXT
    )
    """)

    conn.commit()
    conn.close()



def add_application(company, role, status, applied_date, hr_email):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO applications (company_name, role, status, applied_date, hr_email)
    VALUES (?, ?, ?, ?, ?)
    """, (company, role, status, applied_date, hr_email))

    conn.commit()
    conn.close()

def view_applications():
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM applications")
    rows=cursor.fetchall()

    conn.close()
    return rows

def delete_application(job_id):
    conn=create_connection()
    cursor=conn.cursor()

    cursor.execute("DELETE FROM applications WHERE id=?",(job_id,))
    conn.commit()
    conn.close()

def update_status(job_id,new_status):
    conn=create_connection()
    cursor=conn.cursor()

    cursor.execute("UPDATE applications SET status = ? WHERE id=?",(new_status,job_id))

    conn.commit()
    conn.close()
def search_jobs(keyword):
    conn=create_connection()
    cursor=conn.cursor()

    cursor.execute(
    "SELECT * FROM applications WHERE company_name LIKE ? OR status LIKE ?",
    ('%' + keyword + '%', '%' + keyword + '%')
)
    results = cursor.fetchall()
    conn.close()
    return results

def sort_jobs():
    conn=create_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM applications ORDER BY applied_date DESC")
    results=cursor.fetchall()
    conn.close()
    return results

def filter_by_status(status):
    conn=create_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM applications WHERE status=?", (status,))
    
    results=cursor.fetchall()
    conn.close()
    return results
