from tkinter import *
from tkinter import messagebox
import json
import os

class Person:
    def init(self,name,age):
        self.name=name
        self.age=age

class Student(Person):
    def init(self,name,age,student_id,major):
        super().init(name,age)
        self.student_id=student_id
        self.major=major

    def to_dict(self):
        return {
            "name":self.name,
            "age":self.age,
            "student_id":self.student_id,
            "major":self.major
        }

class StudentManager:
    def init(self,file_name="students.json"):
        self.file_name=file_name
        self.students=[]
        self.load_students()

    def load_students(self):
        try:
            if os.path.exists(self.file_name):
                with open(self.file_name,"r",encoding="utf-8") as file:
                    self.students=json.load(file)
            else:
                self.students=[]
        except:
            self.students=[]

    def save_students(self):
        try:
            with open(self.file_name,"w",encoding="utf-8") as file:
                json.dump(self.students,file,indent=4)
        except Exception as e:
            messagebox.showerror("Error",str(e))

    def add_student(self,student):
        self.students.append(student.to_dict())
        self.save_students()

    def delete_student(self,index):
        self.students.pop(index)
        self.save_students()

manager=StudentManager()

window=Tk()
window.title("Student Manager System")
window.geometry("700x500")
window.config(padx=10,pady=10)

Label(window,text="Name").pack()
name_entry=Entry(window,width=40)
name_entry.pack(pady=5)

Label(window,text="Age").pack()
age_entry=Entry(window,width=40)
age_entry.pack(pady=5)

Label(window,text="Student ID").pack()
id_entry=Entry(window,width=40)
id_entry.pack(pady=5)

Label(window,text="Major").pack()
major_entry=Entry(window,width=40)
major_entry.pack(pady=5)

student_list=Listbox(window,width=80,height=15)
student_list.pack(pady=10)


def refresh_list():
    student_list.delete(0,END)

    for student in manager.students:
        text=f"{student['name']} | Age: {student['age']} | ID: {student['student_id']} | Major: {student['major']}"
        student_list.insert(END,text)


def clear_entries():
    name_entry.delete(0,END)
    age_entry.delete(0,END)
    id_entry.delete(0,END)
    major_entry.delete(0,END)


def add_student_gui():
    try:
        name=name_entry.get().strip()
        age_text=age_entry.get().strip()
        student_id=id_entry.get().strip()
        major=major_entry.get().strip()

        if name=="" or age_text=="" or student_id=="" or major=="":
            messagebox.showwarning("Warning","Please fill all fields")
            return

        age=int(age_text)

        student=Student(name,age,student_id,major)
        manager.add_student(student)

        refresh_list()
        clear_entries()

        messagebox.showinfo("Success","Student added")

    except ValueError:
        messagebox.showerror("Error","Age must be a number")

    except Exception as e:
        messagebox.showerror("Error",str(e))


def delete_student_gui():
    try:
        selected_index=student_list.curselection()

        if not selected_index:
            messagebox.showwarning("Warning","Select a student")
            return

        manager.delete_student(selected_index[0])
        refresh_list()

        messagebox.showinfo("Success","Student deleted")

    except Exception as e:
        messagebox.showerror("Error",str(e))


Button(window,text="Add Student",command=add_student_gui,width=20).pack(pady=5)
Button(window,text="Delete Student",command=delete_student_gui,width=20).pack(pady=5)

refresh_list()

window.mainloop()