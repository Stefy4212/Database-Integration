import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="college_db",
    user="postgres",
    password="Stefy@123"
)

cursor = conn.cursor()

cursor.execute("""python n_plus_one.py
SELECT
s.first_name,
s.last_name,
c.course_name
FROM enrollments e
JOIN students s
ON e.student_id=s.student_id
JOIN courses c
ON e.course_id=c.course_id
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

print("Queries Executed : 1")

cursor.close()
conn.close()