import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task_management.settings')
django.setup()
from tasks.models import Course, Teacher, Club, Student, Profile
from faker import Faker
import random




def populate_db():
   
    fake = Faker()

    # 1️⃣ Create Courses
    courses = []
    for _ in range(5):
        course = Course.objects.create(
            name=fake.job().capitalize(),
            code=fake.bothify(text='???###'),  # random course code like CSE101
            description=fake.paragraph()
        )
        courses.append(course)
    print(f"Created {len(courses)} courses.")

    # 2️⃣ Create Teachers
    teachers = []
    for _ in range(10):
        teacher = Teacher.objects.create(
            name=fake.name(),
            email=fake.unique.email(),
            phone=fake.phone_number(),
            course=random.choice(courses)
        )
        teachers.append(teacher)
    print(f"Created {len(teachers)} teachers.")

    # 3️⃣ Create Clubs
    clubs = []
    club_names = ["Programming Club", "Math Club", "AI Club", "Robotics Club", "Sports Club"]
    for name in club_names:
        club = Club.objects.create(
            name=name,
            description=fake.paragraph()
        )
        clubs.append(club)
    print(f"Created {len(clubs)} clubs.")

    # 4️⃣ Create Students
    students = []
    for _ in range(20):
        student = Student.objects.create(
            name=fake.name(),
            email=fake.unique.email(),
            phn_num=fake.phone_number(),
            course=random.choice(courses)
        )
        # Assign random clubs (1-3 clubs per student)
        student.clubs.set(random.sample(clubs, random.randint(1, 3)))
        students.append(student)
    print(f"Created {len(students)} students.")

    # 5️⃣ Create Profiles
    for student in students:
        Profile.objects.create(
            student=student,
            date_of_birth=fake.date_of_birth(minimum_age=18, maximum_age=25),
            home_address=fake.address()
        )
    print("Created profiles for all students.")

    print("Database populated successfully!")

if __name__ == "__main__":
    populate_db()