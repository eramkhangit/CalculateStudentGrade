"""
Calculate student grades with weighted averages.
Store results in a dictionary and provide statistics.
"""
import os

student_info_file_path = "studentInfo.txt"

# save student data into file 
def save_student_info(students):
    try:
      if student_info_file_path:
        with open(student_info_file_path, 'w', encoding='utf-8') as f :
         
         if len(students) > 0 :     
            for key,data in students.items(): 

             f.write(f'\n{"-"*16} {key} Information{"-"*16}\n')
             f.write(f'Student Name : {key}\n')

             for sub,grade in data["grades"].items():
              f.write(f'{sub} : {grade}\n')

             f.write(f'Average : {data["average"]}\n')
             f.write(f'Letter Grade : {data["letter_grade"]}\n')

            print(f"✓ Data saved to {student_info_file_path}\n")
    except Exception as e:
        print(f"Error saving to file: {e}")

def student_grade():
    students = {}
    while True:
        print("\nStudent Grade Calculator")
        print("1. Add student grades")
        print("2. View and save all students data into studentInfo.txt file ")
        print("3. Find top student")
        print("4. Calculate class average")
        print("5. Exit")

        choice = input("Enter your choice :").strip()

        subs = ["Math", "English", "Science"]
        weights = {'Math': 0.4, 'Science': 0.4, 'English': 0.2}
        
        match choice:
            case "1":
              name = input("Enter student name :").strip().capitalize()
              grades = {}   
                # Add student grades 
              for subject in subs:
                  while True: 
                     grade = input(f'Enter {subject} grade (1-100):'.strip())
                     if grade == "":
                        print("Input cannot be empty")
                        continue

                     try:
                        grade = float(grade)
                        if 0 <= grade <= 100 : 
                           grades[subject] = grade
                           break
                        else:
                          print("Grade must be betweeen 1 to 100 :")
                     except ValueError:
                        print("Error : Invalid grade, please enter a valid number!")

              weighted_sum = 0
              for subject in subs:    
                weighted_sum += grades[subject] * weights[subject] 

              # Determine letter grade
              final_grade = round(weighted_sum, 2)

              if final_grade >= 90:
                letter = 'A'
              elif final_grade >= 80:
                letter = 'B'
              elif final_grade >= 70:
                 letter = 'C'
              elif final_grade >= 60:
                letter = 'D'
              else:
                letter = 'F'

                # store student data 
              students[name] = {
                'grades': grades,
                'average': final_grade,
                'letter_grade': letter
                } 
                  
            case "2" :
                # View all students
               
                if len(students) > 0 :
                  
                  for key,data in students.items():

                    print(f'\n{"-"*10} {key} Information{"-"*10}\n')
                    print(f'Student Name : {key}\n')

                    for sub,grade in data["grades"].items():
                       print(f'{sub} : {grade}')

                    print(f'\nAverage : {data["average"]}\n')
                    print(f'Letter Grade : {data["letter_grade"]} ')

                  # Save student data into file 
                    save_student_info(students=students)

                else:
                    print('Error :No sutdent added yet!')

            case "3":
                # Find top student
                topper = 0
                top_std_name = ""
                for key in students.keys():
                   if students[key]['average'] >= topper:  
                     topper = students[key]['average']
                     top_std_name = key
                print(f'Topper {top_std_name} : {topper}')
        
            case "4" :
                # Calculate class average
                avg_of_clss = 0
                ttl_avg = 0
                ttl_std = 0
                for key in students.keys():  
                     ttl_avg += students[key]['average']  
                     ttl_std += 1
                try:
                   avg_of_clss = round(ttl_avg / ttl_std, 2)
                except ZeroDivisionError:
                   print("Error : No students added yet!")
                   
                print("Average of Class : ",avg_of_clss)

            case "5" :   
                print("Good Bye!")
                break
               
            case _:
                print("Invalid choice, choose (1-5) !")      

student_grade()                  