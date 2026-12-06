import json
import pandas as pd

SOURCE_URL = "https://www.iitrpr.ac.in/maths/"  
with open("batch1.json", "r", encoding="utf-8") as f:
    data = json.load(f)

courses_rows, modules_rows, skills_rows = [], [], []

for c in data:
    code = c["course_code"]
    courses_rows.append({
        "course_code": code,
        "title": c["title"],
        "department": c["department"],
        "credits": c["credits"],
        "semester_offered": c["semester_offered"],
        "course_type": c["course_type"],
        "mode": c["mode"],
        "prerequisites": c["prerequisites"],
        "min_cgpa": c["min_cgpa"],
        "source_url": SOURCE_URL
    })
    for idx, mod in enumerate(c["modules"], start=1):
        modules_rows.append({
            "module_id": f"MOD_{code}_{idx:02d}",
            "course_code": code,
            "skill_id": mod["skill_id"],
            "title": mod["title"],
            "estimated_hours": mod["estimated_hours"]
        })
    for sk in c["course_skills"]:
        skills_rows.append({
            "course_code": code,
            "skill_id": sk["skill_id"],
            "relation_type": sk["relation_type"],
            "proficiency_gained": sk["proficiency_gained"]
        })

pd.DataFrame(courses_rows).to_csv("courses.csv", index=False)
pd.DataFrame(modules_rows).to_csv("syllabus_modules.csv", index=False)
pd.DataFrame(skills_rows).to_csv("course_skills.csv", index=False)
print("Successfully generated all 3 CSVs!")