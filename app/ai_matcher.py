import ollama


def match_job(profile, job_description):

    prompt = f"""
    Compare this resume with job description.

    RESUME:
    {profile}

    JOB:
    {job_description}

    Return ONLY in this format:

    Score: 85

    Strengths:
    - Laravel
    - PHP
    - MySQL

    Missing Skills:
    - AWS

    Apply:
    Yes
    """

    response = ollama.chat(
        model='llama3',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    return response['message']['content']