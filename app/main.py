from app.bots.linkedin_bot import LinkedInBot

from app.resume_reader import read_resume

from app.ai_matcher import match_job

from app.job_logger import save_job


# READ RESUME
resume_text = read_resume(
    r"D:\Other Projects\ai_job_agent\uploads\resume.pdf"
)

# START BOT
bot = LinkedInBot()

# LOGIN
bot.login()

# SEARCH JOBS
bot.search_jobs("Laravel Developer")

# GET JOBS
jobs = bot.get_jobs()


# LOOP JOBS
# LOOP JOBS
for job in jobs:

    print("\n====================")
    print("TITLE:", job['title'])

    # GET JOB DESCRIPTION
    description = job['description']

    if not description:

        print("No description found")

        continue

    # AI MATCH
    result = match_job(
        resume_text,
        description
    )

    print(result)

    # SIMPLE SCORE EXTRACTION
    try:

        import re

        score = re.search(r'(\d+)', result)

        if score:

            match_score = int(score.group(1))

        else:

            match_score = 0

    except:

        match_score = 0

    print("MATCH SCORE:", match_score)
    apply_result = {
        "status": "skipped",
        "message": "",
        "screenshot": ""
    }
    # APPLY IF GOOD MATCH
    if match_score >= 80:

        print("Applying Job...")

        bot.apply_to_job()
        
        resume_path = "resume.pdf"

        save_job({

            "title": job["title"],

            "company": job["company"],

            "location": job.get("location", ""),

            "linkedin_url": bot.driver.current_url,

            "description": job["description"],

            "match_score": match_score,

            "ai_response": result,

            "apply_status": apply_result["status"],

            "error_message": apply_result["message"],

            "easy_apply": 1,

            "resume_path": resume_path,

            "screenshot_path": apply_result["screenshot"]

        })


    else:

        print("Skipped")