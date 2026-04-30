import streamlit as st
import random

st.title("AI Timetable Generator")

subjects = ["AIML", "AICD", "DM", "ES&IoT", "HAD"]

teachers = {
    "AIML": "A",
    "AICD": "B",
    "DM": "C",
    "ES&IoT": "D",
    "HAD": "E"
}

subject_hours = {
    "AIML": 6,
    "AICD": 8,
    "DM": 7,
    "ES&IoT": 7,
    "HAD": 8
}

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
periods = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]

if st.button("Generate Timetable"):

    timetable = {}
    teacher_daily_count = {day: {t: 0 for t in teachers.values()} for day in days}
    subject_count = {sub: 0 for sub in subjects}

    for day in days:
        daily_subject_count = {}

        for period in periods:
            slot = (day, period)

            if period == "P4":
                timetable[slot] = "LUNCH"
                continue

            assigned = False
            attempts = 0

            while not assigned and attempts < 100:
                subject = random.choice(subjects)
                teacher = teachers[subject]

                if (
                    subject_count[subject] < subject_hours[subject]
                    and teacher_daily_count[day][teacher] < 5
                    and daily_subject_count.get(subject, 0) < 2
                ):
                    timetable[slot] = subject
                    subject_count[subject] += 1
                    teacher_daily_count[day][teacher] += 1
                    daily_subject_count[subject] = daily_subject_count.get(subject, 0) + 1
                    assigned = True

                attempts += 1

            if not assigned:
                timetable[slot] = "PET"

    st.write("### Timetable")

    for p in periods:
        row = [timetable[(d, p)] for d in days]
        st.write(p, row)
