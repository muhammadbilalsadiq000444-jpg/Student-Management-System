from database import connect_db
# Add students
def add_student(student):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""INSERT INTO students VALUES (?,?,?,?,?,?)""",
                   (student.student_id,
                   student.name,
                   student.age,

                   student.grade,
                   student.attendence,
                   student.email

                   ))
    conn.commit()
    conn.close()
    print ("Students added successfully")

# view students
def view_students():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    for s in students:
        print (s)

    conn.close()

# delete students
def delete_students(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id))
    conn.commit()
    conn.close()

# update students
def update_students(student_id, grade):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE students 
    SET grade = ?
    WHERE student_id = ?""",(grade, student_id))

    conn.commit()
    conn.close()

    print("Student Updated")


