import sqlite3


# Connect to SQLite database
connection = sqlite3.connect("student.db")

# Create cursor
cursor = connection.cursor()


# Drop table if already exists
cursor.execute("DROP TABLE IF EXISTS STUDENT")


# Create STUDENT table
table_info = """
CREATE TABLE STUDENT(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    NAME VARCHAR(50),
    CLASS VARCHAR(50),
    SECTION VARCHAR(10),
    MARKS INT,
    AGE INT,
    GENDER VARCHAR(10),
    CITY VARCHAR(50),
    EMAIL VARCHAR(100),
    ATTENDANCE FLOAT,
    GRADE VARCHAR(5)
)
"""

cursor.execute(table_info)


# Insert hardcoded student records

students = [

    ("Aarav Sharma", "Data Science", "A", 91, 21, "Male", "Delhi", "aarav@gmail.com", 92.5, "A"),
    ("Vivaan Verma", "Machine Learning", "B", 88, 22, "Male", "Mumbai", "vivaan@gmail.com", 89.2, "A"),
    ("Aditya Singh", "Artificial Intelligence", "A", 95, 20, "Male", "Bangalore", "aditya@gmail.com", 96.1, "A+"),
    ("Vihaan Patel", "Cyber Security", "C", 76, 23, "Male", "Ahmedabad", "vihaan@gmail.com", 80.4, "B"),
    ("Arjun Gupta", "Cloud Computing", "B", 84, 21, "Male", "Pune", "arjun@gmail.com", 87.8, "A"),
    ("Sai Kumar", "Web Development", "A", 79, 22, "Male", "Hyderabad", "sai@gmail.com", 75.2, "B"),
    ("Reyansh Malik", "DevOps", "D", 68, 24, "Male", "Jaipur", "reyansh@gmail.com", 71.0, "C"),
    ("Krishna Kapoor", "Blockchain", "A", 92, 20, "Male", "Delhi", "krishna@gmail.com", 95.5, "A+"),
    ("Ishaan Yadav", "Software Engineering", "B", 81, 23, "Male", "Lucknow", "ishaan@gmail.com", 82.6, "A"),
    ("Shaurya Tiwari", "Data Science", "C", 73, 22, "Male", "Noida", "shaurya@gmail.com", 70.1, "B"),

    ("Ananya Sharma", "Machine Learning", "A", 97, 21, "Female", "Delhi", "ananya@gmail.com", 97.5, "A+"),
    ("Diya Verma", "Artificial Intelligence", "B", 89, 20, "Female", "Mumbai", "diya@gmail.com", 90.0, "A"),
    ("Saanvi Singh", "Cyber Security", "A", 93, 22, "Female", "Pune", "saanvi@gmail.com", 94.2, "A+"),
    ("Aadhya Patel", "Cloud Computing", "C", 74, 21, "Female", "Ahmedabad", "aadhya@gmail.com", 76.4, "B"),
    ("Myra Gupta", "Web Development", "B", 86, 23, "Female", "Kolkata", "myra@gmail.com", 88.5, "A"),
    ("Riya Kumar", "DevOps", "A", 90, 22, "Female", "Hyderabad", "riya@gmail.com", 91.8, "A"),
    ("Kiara Malik", "Blockchain", "D", 62, 24, "Female", "Chandigarh", "kiara@gmail.com", 65.0, "C"),
    ("Navya Kapoor", "Software Engineering", "B", 78, 20, "Female", "Delhi", "navya@gmail.com", 79.3, "B"),
    ("Pari Yadav", "Data Science", "A", 94, 21, "Female", "Lucknow", "pari@gmail.com", 95.7, "A+"),
    ("Meera Tiwari", "Machine Learning", "C", 69, 23, "Female", "Noida", "meera@gmail.com", 72.2, "C"),

    ("Rohan Sharma", "Artificial Intelligence", "B", 83, 22, "Male", "Delhi", "rohan@gmail.com", 84.9, "A"),
    ("Kunal Verma", "Cyber Security", "A", 91, 20, "Male", "Mumbai", "kunal@gmail.com", 92.1, "A"),
    ("Rahul Singh", "Cloud Computing", "D", 57, 24, "Male", "Bangalore", "rahul@gmail.com", 60.5, "D"),
    ("Mohit Patel", "Web Development", "B", 80, 22, "Male", "Ahmedabad", "mohit@gmail.com", 81.3, "A"),
    ("Amit Gupta", "DevOps", "A", 88, 21, "Male", "Pune", "amit@gmail.com", 89.7, "A"),
    ("Suresh Kumar", "Blockchain", "C", 71, 23, "Male", "Hyderabad", "suresh@gmail.com", 74.1, "B"),
    ("Vikas Malik", "Software Engineering", "B", 85, 22, "Male", "Jaipur", "vikas@gmail.com", 86.9, "A"),
    ("Deepak Kapoor", "Data Science", "A", 96, 20, "Male", "Delhi", "deepak@gmail.com", 97.2, "A+"),
    ("Nitin Yadav", "Machine Learning", "D", 52, 24, "Male", "Lucknow", "nitin@gmail.com", 55.0, "D"),
    ("Pankaj Tiwari", "Artificial Intelligence", "C", 75, 23, "Male", "Noida", "pankaj@gmail.com", 77.5, "B"),

    ("Sneha Sharma", "Cyber Security", "A", 98, 21, "Female", "Delhi", "sneha@gmail.com", 98.0, "A+"),
    ("Pooja Verma", "Cloud Computing", "B", 87, 22, "Female", "Mumbai", "pooja@gmail.com", 88.8, "A"),
    ("Kavya Singh", "Web Development", "A", 93, 20, "Female", "Bangalore", "kavya@gmail.com", 94.6, "A+"),
    ("Neha Patel", "DevOps", "C", 70, 24, "Female", "Ahmedabad", "neha@gmail.com", 72.4, "B"),
    ("Simran Gupta", "Blockchain", "B", 82, 21, "Female", "Pune", "simran@gmail.com", 84.3, "A"),
    ("Payal Kumar", "Software Engineering", "A", 89, 23, "Female", "Hyderabad", "payal@gmail.com", 90.5, "A"),
    ("Tanya Malik", "Data Science", "D", 60, 22, "Female", "Jaipur", "tanya@gmail.com", 63.7, "C"),
    ("Nisha Kapoor", "Machine Learning", "B", 77, 20, "Female", "Delhi", "nisha@gmail.com", 78.8, "B"),
    ("Isha Yadav", "Artificial Intelligence", "A", 95, 21, "Female", "Lucknow", "isha@gmail.com", 96.3, "A+"),
    ("Komal Tiwari", "Cyber Security", "C", 72, 24, "Female", "Noida", "komal@gmail.com", 74.5, "B"),

    ("Yash Sharma", "Cloud Computing", "B", 84, 22, "Male", "Delhi", "yash@gmail.com", 85.1, "A"),
    ("Harsh Verma", "Web Development", "A", 90, 20, "Male", "Mumbai", "harsh@gmail.com", 91.2, "A"),
    ("Laksh Singh", "DevOps", "D", 58, 24, "Male", "Bangalore", "laksh@gmail.com", 61.4, "D"),
    ("Manav Patel", "Blockchain", "B", 81, 21, "Male", "Ahmedabad", "manav@gmail.com", 82.8, "A"),
    ("Aryan Gupta", "Software Engineering", "A", 97, 22, "Male", "Pune", "aryan@gmail.com", 98.1, "A+"),
    ("Dhruv Kumar", "Data Science", "C", 73, 23, "Male", "Hyderabad", "dhruv@gmail.com", 75.6, "B"),
    ("Ritik Malik", "Machine Learning", "B", 86, 20, "Male", "Jaipur", "ritik@gmail.com", 87.4, "A"),
    ("Kartik Kapoor", "Artificial Intelligence", "A", 92, 21, "Male", "Delhi", "kartik@gmail.com", 93.9, "A+"),
    ("Abhay Yadav", "Cyber Security", "D", 55, 24, "Male", "Lucknow", "abhay@gmail.com", 57.8, "D"),
    ("Shivam Tiwari", "Cloud Computing", "B", 79, 22, "Male", "Noida", "shivam@gmail.com", 80.9, "A")

]


# Insert all records
cursor.executemany(
    """
    INSERT INTO STUDENT(
        NAME,
        CLASS,
        SECTION,
        MARKS,
        AGE,
        GENDER,
        CITY,
        EMAIL,
        ATTENDANCE,
        GRADE
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    students
)


# Commit changes
connection.commit()

# Close connection
connection.close()


print("Database created successfully with 50 student records.")