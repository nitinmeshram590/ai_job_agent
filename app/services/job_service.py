from sqlalchemy import text
from app.db import engine

def save_job(job):

    try:

        with engine.connect() as conn:

            check_query = text("""
                SELECT id FROM jobs
                WHERE title=:title
                AND company=:company
            """)

            existing = conn.execute(check_query, {
                "title": job['title'],
                "company": job['company']
            }).fetchone()

            if existing:
                print("Job already exists")
                return

            insert_query = text("""
                INSERT INTO jobs(title, company)
                VALUES(:title, :company)
            """)

            conn.execute(insert_query, {
                "title": job['title'],
                "company": job['company']
            })

            conn.commit()

            print("Job saved successfully")

    except Exception as e:
        print("ERROR:", e)