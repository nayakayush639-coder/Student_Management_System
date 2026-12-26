

from src.db_connection import get_connection

print("\n" + "=" * 50)
print("          STUDENT MANAGEMENT SYSTEM")
print("=" * 50)
print("       Welcome to Student Management!")
print("       Python + MySQL Database Project")
print("=" * 50)


while True:

    print("\n" + "-" * 50)
    print("                  MAIN MENU")
    print("-" * 50)

    print("  1. Add New Student")
    print("  2. View All Students")
    print("  3. Search Student")
    print("  4. Update Student Details")
    print("  5. Delete Student")
    print("  6. Change Student Roll Number")
    print("  7. Exit Application")

    print("-" * 50)

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\n========== ADD NEW STUDENT ==========")

        try:
            roll = int(input("Enter Roll Number: "))

            if roll <= 0:
                print("Roll Number must be positive!")
                continue

            name = input("Enter Student Name: ").strip()

            if not name:
                print("Student Name cannot be empty!")
                continue

            age = int(input("Enter Age: "))

            if age < 1 or age > 100:
                print("Age must be between 1 and 100!")
                continue

            course = input("Enter Course: ").strip()

            if not course:
                print("Course cannot be empty!")
                continue

            city = input("Enter City: ").strip()

            if not city:
                print("City cannot be empty!")
                continue

            marks = float(input("Enter Marks: "))

            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100!")
                continue

            connection = get_connection()

            if connection:
                cursor = connection.cursor()

                query = """
                INSERT INTO STUDENT
                (ROLL_NO, NAME, AGE, COURSE, CITY, MARKS)
                VALUES (%s, %s, %s, %s, %s, %s)
                """

                values = (roll, name, age, course, city, marks)

                cursor.execute(query, values)
                connection.commit()

                print("\nStudent added successfully to MySQL!")

                cursor.close()
                connection.close()

        except ValueError:
            print("Please enter valid numeric values for Roll Number, Age and Marks.")

        except Exception as error:
            print("Error:", error)

    elif choice == "2":

        print("\n==================== STUDENT RECORDS ====================")

        connection = get_connection()

        if connection:

            cursor = connection.cursor()

            query = """
            SELECT ROLL_NO, NAME, AGE, COURSE, CITY, MARKS
            FROM STUDENT
            ORDER BY ROLL_NO
            """

            cursor.execute(query)

            records = cursor.fetchall()

            if len(records) == 0:

                print("No student records found.")

            else:

                print("-" * 85)
                print(
                    f"{'Roll No':<10}"
                    f"{'Name':<20}"
                    f"{'Age':<6}"
                    f"{'Course':<12}"
                    f"{'City':<20}"
                    f"{'Marks':<8}"
                )
                print("-" * 85)

                for student in records:

                    marks = student[5] if student[5] is not None else "N/A"

                    print(
                        f"{student[0]:<10}"
                        f"{student[1]:<20}"
                        f"{student[2]:<6}"
                        f"{student[3]:<12}"
                        f"{student[4]:<20}"
                        f"{str(marks):<8}"
                    )

                print("-" * 85)
                print("Total Students:", len(records))

            cursor.close()
            connection.close()

    
    elif choice == "3":

        print("\n========== SEARCH STUDENT ==========")

        try:
            search_roll = int(input("Enter Roll Number to Search: "))

            connection = get_connection()

            if connection is None:
                print("Database connection failed.")
                continue

            cursor = connection.cursor()

            query = """
            SELECT ROLL_NO, NAME, AGE, COURSE, CITY, MARKS
            FROM STUDENT
            WHERE ROLL_NO = %s
            """

            cursor.execute(query, (search_roll,))

            student = cursor.fetchone()

            if student:
                print("\nStudent Found!")
                print("------------------------------")
                print("Roll Number:", student[0])
                print("Name:", student[1])
                print("Age:", student[2])
                print("Course:", student[3])
                print("City:", student[4])
                print("Marks:", student[5])
                print("------------------------------")

            else:
                print("Student Not Found!")

            cursor.close()
            connection.close()

        except ValueError:
            print("Please enter a valid roll number.")

        except Exception as error:
            print("Error:", error)
    elif choice == "4":

        print("\n========== UPDATE STUDENT ==========")

        try:
            update_roll = int(input("Enter Roll Number to Update: "))

            connection = get_connection()

            if connection is None:
                print("Database connection failed.")
                continue

            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM STUDENT WHERE ROLL_NO = %s",
                (update_roll,)
            )

            student = cursor.fetchone()

            if student:

                print("\nStudent Found!")
                print("Current Name:", student[1])
                print("Current Age:", student[2])
                print("Current Course:", student[3])
                print("Current City:", student[4])
                print("Current Marks:", student[5])

                print("\nEnter New Details:")

                new_name = input("Enter New Name: ").strip()

                if not new_name:
                    print("Name cannot be empty!")
                    continue

                new_age = int(input("Enter New Age: "))

                if new_age < 1 or new_age > 100:
                    print("Age must be between 1 and 100!")
                    continue

                new_course = input("Enter New Course: ").strip()

                if not new_course:
                    print("Course cannot be empty!")
                    continue

                new_city = input("Enter New City: ").strip()

                if not new_city:
                    print("City cannot be empty!")
                    continue

                new_marks = float(input("Enter New Marks: "))

                if new_marks < 0 or new_marks > 100:
                    print("Marks must be between 0 and 100!")
                    continue
                query = """
                UPDATE STUDENT
                SET NAME = %s, AGE = %s, COURSE = %s,
                    CITY = %s, MARKS = %s
                WHERE ROLL_NO = %s
                """

                values = (
                    new_name, new_age, new_course,
                    new_city, new_marks, update_roll
                )
                cursor.execute(query, values)
                connection.commit()

                print("\nStudent Details Updated Successfully!")

            else:
                print("Student Not Found!")

            cursor.close()
            connection.close()

        except ValueError:
            print("Please enter valid details.")

        except Exception as error:
            print("Error:", error)
    elif choice == "5":

        print("\n========== DELETE STUDENT ==========")

        try:
            delete_roll = int(input("Enter Roll Number to Delete: "))

            if delete_roll <= 0:
                print("Roll Number must be positive!")
                continue

            connection = get_connection()

            if connection is None:
                print("Database connection failed.")
                continue

            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM STUDENT WHERE ROLL_NO = %s",
                (delete_roll,)
            )

            student = cursor.fetchone()

            if student:

                print("\nStudent Found!")
                print("Roll Number:", student[0])
                print("Name:", student[1])
                print("Course:", student[3])

                confirm = input("\nAre you sure you want to delete this student? (yes/no): ")

                if confirm.lower() == "yes":

                    cursor.execute(
                        "DELETE FROM STUDENT WHERE ROLL_NO = %s",
                        (delete_roll,)
                    )

                    connection.commit()

                    print("\nStudent Deleted Successfully!")

                else:
                    print("\nDeletion Cancelled.")

            else:
                print("\nStudent Not Found!")

            cursor.close()
            connection.close()

        except ValueError:
            print("Please enter a valid roll number.")

        except Exception as error:
            print("Error:", error)
    
    elif choice == "6":

        print("\n========== CHANGE STUDENT ROLL NUMBER ==========")

        try:
            old_roll = int(input("Enter Current Roll Number: "))

            if old_roll <= 0:
                print("Roll Number must be positive!")
                continue

            connection = get_connection()

            if connection is None:
                print("Database connection failed.")
                continue

            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM STUDENT WHERE ROLL_NO = %s",
                (old_roll,)
            )

            student = cursor.fetchone()

            if student:

                print("\nStudent Found!")
                print("Name:", student[1])
                print("Current Roll Number:", student[0])

                new_roll = int(input("Enter New Roll Number: "))

                if new_roll <= 0:
                    print("New Roll Number must be positive!")

                elif new_roll == old_roll:
                    print("New Roll Number is the same!")

                else:
                    cursor.execute(
                        "SELECT ROLL_NO FROM STUDENT WHERE ROLL_NO = %s",
                        (new_roll,)
                    )

                    existing = cursor.fetchone()

                    if existing:
                        print("This Roll Number already exists!")

                    else:
                        cursor.execute(
                            "UPDATE STUDENT SET ROLL_NO = %s WHERE ROLL_NO = %s",
                            (new_roll, old_roll)
                        )

                        connection.commit()

                        print("\nRoll Number Changed Successfully!")
                        print("Old Roll Number:", old_roll)
                        print("New Roll Number:", new_roll)

            else:
                print("Student Not Found!")

            cursor.close()
            connection.close()

        except ValueError:
            print("Please enter a valid Roll Number.")

        except Exception as error:
            print("Error:", error)

    elif choice == "7":

        print("\nThank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")