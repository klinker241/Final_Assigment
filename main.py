from tkinter import *
from tkinter import messagebox
import json
import os


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, student_id, major):
        super().__init__(name, age)
        self.student_id = student_id
        self.major = major

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "student_id": self.student_id,
            "major": self.major
        }


class StudentManager:
    def __init__(self):
        self.file_name = "students.json"
        self.students = []

        self.load_students()

    def load_students(self):
        try:
            if not os.path.exists(self.file_name):
                with open(self.file_name, "w") as file:
                    json.dump([], file)

            with open(self.file_name, "r") as file:
                self.students = json.load(file)

        except:
            self.students = []

    def save_students(self):
        with open(self.file_name, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self, student):
        self.students.append(student.to_dict())
        self.save_students()

    def delete_student(self, index):
        self.students.pop(index)
        self.save_students()


manager = StudentManager()

window = Tk()
window.title("Student Manager")
window.geometry("700x500")


Label(window, text="Name").pack()
name_entry = Entry(window, width=40)
name_entry.pack()

Label(window, text="Age").pack()
age_entry = Entry(window, width=40)
age_entry.pack()

Label(window, text="Student ID").pack()
id_entry = Entry(window, width=40)
id_entry.pack()

Label(window, text="Major").pack()
major_entry = Entry(window, width=40)
major_entry.pack()

student_list = Listbox(window, width=80, height=15)
student_list.pack(pady=10)


def refresh_list():
    student_list.delete(0, END)

    for student in manager.students:
        text = f"{student['name']} | Age: {student['age']} | ID: {student['student_id']} | Major: {student['major']}"
        student_list.insert(END, text)


def clear_fields():
    name_entry.delete(0, END)
    age_entry.delete(0, END)
    id_entry.delete(0, END)
    major_entry.delete(0, END)


def add_student_gui():
    try:
        name = name_entry.get()
        age = int(age_entry.get())
        student_id = id_entry.get()
        major = major_entry.get()

        if name == "" or student_id == "" or major == "":
            messagebox.showerror("Error", "Fill all fields")
            return

        student = Student(name, age, student_id, major)

        manager.add_student(student)

        refresh_list()
        clear_fields()

    except ValueError:
        messagebox.showerror("Error", "Age must be number")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def delete_student_gui():
    try:
        selected = student_list.curselection()

        if len(selected) == 0:
            messagebox.showerror("Error", "Select student")
            return

        index = selected[0]

        manager.delete_student(index)

        refresh_list()

    except Exception as e:
        messagebox.showerror("Error", str(e))


Button(
    window,
    text="Add Student",
    command=add_student_gui,
    width=20
).pack(pady=5)

Button(
    window,
    text="Delete Student",
    command=delete_student_gui,
    width=20
).pack(pady=5)

refresh_list()

window.mainloop()