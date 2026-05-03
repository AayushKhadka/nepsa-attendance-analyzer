import csv
import random
from datetime import datetime, timedelta


first_names = [
    "Ayush", "Aarav", "Bibek", "Diya", "Ishaan", "Kritika", "Manish",
    "Nisha", "Prabin", "Rajesh", "Sita", "Suman", "Anjali", "Bishal",
    "Deepa", "Hari", "Kabita", "Niraj", "Puja", "Sanjay"
]

last_names = [
    "Khadka", "Sharma", "Thapa", "Gurung", "Shrestha", "Magar", "Rai",
    "Limbu", "Tamang", "Adhikari", "Karki", "Bhattarai", "Poudel"
]

events = [
    "Welcome Mixer",
    "Dashain Celebration",
    "Tihar Festival",
    "Cultural Night",
    "Street Food Festival",
    "Holi Celebration",
    "Nepali New Year",
    "End of Year Banquet"
]


majors = [
    "Computer Science", "Business", "Nursing", "Engineering",
    "Biology", "Psychology", "Accounting", "Information Technology"
]


random.seed(42)

members = []

for i in range(1, 151):
    first = random.choice(first_names)
    last = random.choice(last_names)
    member = {
        "member_id": f"NEPSA{i:03d}",
        "name": f"{first} {last}",
        "major": random.choice(majors),
        "year": random.choice(["Freshman", "Sophomore", "Junior", "Senior"])
    }
    members.append(member)


# Generate attendance records
attendance_records = []

# Each event happens on a specific date during the academic year
event_dates = {
    "Welcome Mixer": datetime(2025, 9, 5),
    "Dashain Celebration": datetime(2025, 10, 12),
    "Tihar Festival": datetime(2025, 11, 1),
    "Cultural Night": datetime(2025, 11, 22),
    "Street Food Festival": datetime(2026, 4, 14),
    "Holi Celebration": datetime(2026, 3, 15),
    "Nepali New Year": datetime(2026, 4, 13),
    "End of Year Banquet": datetime(2026, 5, 3)
}

for event in events:
    # Each event has a random attendance between 40 and 80
    num_attendees = random.randint(40, 80)
    
    # Randomly pick that many members
    attendees = random.sample(members, num_attendees)
    
    for member in attendees:
        record = {
            "member_id": member["member_id"],
            "name": member["name"],
            "major": member["major"],
            "year": member["year"],
            "event": event,
            "date": event_dates[event].strftime("%Y-%m-%d")
        }
        attendance_records.append(record)

# Save to CSV
output_path = "data/sample_attendance.csv"

with open(output_path, "w", newline="") as csvfile:
    fieldnames = ["member_id", "name", "major", "year", "event", "date"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    
    writer.writeheader()
    writer.writerows(attendance_records)

print(f"✅ Saved {len(attendance_records)} records to {output_path}")