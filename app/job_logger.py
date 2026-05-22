from sqlalchemy import text
from app.db import engine


def save_job(data):

    try:

        with engine.connect() as conn:

            query = text("""

                INSERT INTO linkedin_job_applications (

                    title,
                    company,
                    location,
                    linkedin_url,
                    description,
                    match_score,
                    ai_response,
                    apply_status,
                    error_message,
                    easy_apply,
                    resume_path,
                    screenshot_path

                )

                VALUES (

                    :title,
                    :company,
                    :location,
                    :linkedin_url,
                    :description,
                    :match_score,
                    :ai_response,
                    :apply_status,
                    :error_message,
                    :easy_apply,
                    :resume_path,
                    :screenshot_path

                )

            """)

            conn.execute(query, {

                "title": data.get("title"),
                "company": data.get("company"),
                "location": data.get("location"),
                "linkedin_url": data.get("linkedin_url"),
                "description": data.get("description"),
                "match_score": data.get("match_score"),
                "ai_response": data.get("ai_response"),
                "apply_status": data.get("apply_status"),
                "error_message": data.get("error_message"),
                "easy_apply": data.get("easy_apply"),
                "resume_path": data.get("resume_path"),
                "screenshot_path": data.get("screenshot_path")

            })

            conn.commit()

            print("Job saved to DB")

    except Exception as e:

        print("DB ERROR:", e)