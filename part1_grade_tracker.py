# Task 1: Data Parsing & Profile Cleaning

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

good_students_list = []

# looping through raw data to clean it up
for stud in raw_students:
    # fix the name spacing and caps
    fixed_name = stud["name"].strip().title()
    
    # make roll an int
    roll_num = int(stud["roll"])
    
    # split the marks by comma and space, then turn to ints
    string_marks = stud["marks_str"].split(", ")
    number_marks = []
    for m in string_marks:
        number_marks.append(int(m))
        
    # check if name is only letters
    # removing spaces first so it doesn't count the space between first/last name as a symbol
    name_no_spaces = fixed_name.replace(" ", "")
    if name_no_spaces.isalpha():
        print(f"{fixed_name} - ✓ Valid name")
    else:
        print(f"{fixed_name} - ✗ Invalid name")
        
    # print the profile card requested
    print("================================")
    print(f"Student : {fixed_name}")
    print(f"Roll No : {roll_num}")
    print(f"Marks   : {number_marks}")
    print("================================\n")
    
    # saving the clean stuff for later
    good_students_list.append({
        "name": fixed_name,
        "roll": roll_num,
        "marks": number_marks
    })

# looking for student 103
for s in good_students_list:
    if s["roll"] == 103:
        print("Student 103 Name in CAPS:", s["name"].upper())
        print("Student 103 Name in lowercase:", s["name"].lower())
        print("\n")


# Task 2: Marks Analysis

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# 1. give grades for each subject
for i in range(len(subjects)):
    current_sub = subjects[i]
    current_mark = marks[i]
    
    if current_mark >= 90:
        grade = "A+"
    elif current_mark >= 80:
        grade = "A"
    elif current_mark >= 70:
        grade = "B"
    elif current_mark >= 60:
        grade = "C"
    else:
        grade = "F"
        
    print(f"{current_sub}: {current_mark} -> Grade {grade}")

# 2. figure out totals and averages
total = sum(marks)
avg = round(total / len(marks), 2)

best_mark = max(marks)
worst_mark = min(marks)
# find the position of the best/worst mark to match with the subject list
best_sub = subjects[marks.index(best_mark)]
worst_sub = subjects[marks.index(worst_mark)]

print(f"\nTotal marks: {total}")
print(f"Average: {avg}")
print(f"Best subject is {best_sub} with {best_mark}")
print(f"Worst subject is {worst_sub} with {worst_mark}\n")

# 3. while loop to add more subjects
added_count = 0

while True:
    new_sub = input("Type a new subject name (or type 'done' to stop): ")
    if new_sub.lower() == "done":
        break
        
    new_mark_str = input(f"What marks did you get in {new_sub}? (0-100): ")
    
    # 4. make sure they typed a real number
    if not new_mark_str.isdigit():
        print("Whoops, that's not a valid number. Try again.")
        continue
        
    new_mark = int(new_mark_str)
    
    if new_mark < 0 or new_mark > 100:
        print("Hold on, marks have to be between 0 and 100.")
        continue
        
    # add them to the lists if it worked
    subjects.append(new_sub)
    marks.append(new_mark)
    added_count += 1
    print(f"Successfully added {new_sub}!")

# calculate new average
new_total = sum(marks)
new_avg = round(new_total / len(marks), 2)
print(f"\nYou added {added_count} new subjects.")
print(f"Your new average across all subjects is {new_avg}\n")


# Task 3: Class Performance Summary

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

passed_students = 0
failed_students = 0
all_averages = []
top_score = 0
top_student = ""

print("Name               | Average | Status")
print("----------------------------------------")

for student_tuple in class_data:
    name = student_tuple[0]
    grades = student_tuple[1]
    
    stu_avg = round(sum(grades) / len(grades), 2)
    all_averages.append(stu_avg)
    
    if stu_avg >= 60:
        status = "Pass"
        passed_students += 1
    else:
        status = "Fail"
        failed_students += 1
        
    # check if they are the new highest scorer
    if stu_avg > top_score:
        top_score = stu_avg
        top_student = name
        
    # print the row, making it look somewhat neat with spaces
    print(f"{name:<18} |  {stu_avg:.2f}  | {status}")

class_avg = round(sum(all_averages) / len(all_averages), 2)

print("\n--- Summary ---")
print(f"Passed: {passed_students}")
print(f"Failed: {failed_students}")
print(f"Class Topper: {top_student} with {top_score}")
print(f"Overall Class Average: {class_avg}\n")


# Task 4: String Manipulation Utility

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# 1. clean the edges
clean_essay = essay.strip()
print("1. Cleaned up:", clean_essay)

# 2. title case
print("2. Title Case:", clean_essay.title())

# 3. count the word python
word_count = clean_essay.count("python")
print(f"3. The word 'python' shows up {word_count} times.")

# 4. swap it with snake emoji
snake_essay = clean_essay.replace("python", "Python 🐍")
print("4. With emoji:", snake_essay)

# 5. split into list of sentences
sentences = clean_essay.split(". ")
print("5. Sentence List:", sentences)

# 6. print numbered sentences
print("6. Numbered list:")
counter = 1
for s in sentences:
    # make sure there is a period at the end
    if not s.endswith("."):
        s = s + "."
    print(f"{counter}. {s}")
    counter += 1