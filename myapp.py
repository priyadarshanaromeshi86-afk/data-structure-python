import tkinter as tk
from tkinter import ttk, messagebox
from circular_queue import CircularQueue
from stack import Stack
from linked_list import LinkedList
from sorting import quick_sort

waiting_list = CircularQueue(5)
activity_log = Stack()
participants = LinkedList()

def register_student():
    name = name_entry.get()
    student_id = id_entry.get()

    if name == "" or student_id == "":
        messagebox.showwarning("Warning", "Please enter both Name and ID")
        return

    data = f"{name} ({student_id})"
    result = waiting_list.enqueue(data)

    activity_log.push(f"Registered: {data}")
    display_output([result])

    messagebox.showinfo("Success", "Student added to waiting list")

def remove_student():
    result = waiting_list.dequeue()
    activity_log.push("Removed a student from waiting list")

    display_output([result])

def view_waiting_list():
    display_output(waiting_list.display())

def confirm_participant():
    name = name_entry.get()
    student_id = id_entry.get()

    if name == "" or student_id == "":
        messagebox.showwarning("Warning", "Enter details first")
        return

    data = f"{name} ({student_id})"
    participants.add(data)

    activity_log.push(f"Confirmed: {data}")
    messagebox.showinfo("Success", "Participant confirmed")

def view_participants():
    display_output(participants.display())

def sort_participants():
    data = participants.display()
    sorted_data = quick_sort(data)

    activity_log.push("Participants sorted")
    display_output(sorted_data)

def show_activity_log():
    display_output(activity_log.display())

def clear_inputs():
    name_entry.delete(0, tk.END)
    id_entry.delete(0, tk.END)

def display_output(data):
    output_box.delete(0, tk.END)
    for item in data:
        output_box.insert(tk.END, item)

app = tk.Tk()
app.title("Workshop Registration Manager")
app.geometry("550x520")
app.configure(bg="#e6f2ff")

title = tk.Label(app, text="Workshop Registration System",
                 font=("Helvetica", 18, "bold"), bg="#e6f2ff", fg="#003366")
title.pack(pady=10)

input_frame = tk.Frame(app, bg="#e6f2ff")
input_frame.pack(pady=5)

tk.Label(input_frame, text="Name:", bg="#e6f2ff").grid(row=0, column=0, padx=5)
name_entry = tk.Entry(input_frame, width=25)
name_entry.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Student ID:", bg="#e6f2ff").grid(row=1, column=0, padx=5)
id_entry = tk.Entry(input_frame, width=25)
id_entry.grid(row=1, column=1, padx=5)

ttk.Button(input_frame, text="Clear", command=clear_inputs).grid(row=0, column=2, padx=10)

button_frame = tk.Frame(app, bg="#e6f2ff")
button_frame.pack(pady=10)

ttk.Button(button_frame, text="Register Student", command=register_student).grid(row=0, column=0, padx=5, pady=5)
ttk.Button(button_frame, text="Remove from Waiting", command=remove_student).grid(row=0, column=1, padx=5, pady=5)
ttk.Button(button_frame, text="View Waiting List", command=view_waiting_list).grid(row=0, column=2, padx=5, pady=5)

ttk.Button(button_frame, text="Confirm Participant", command=confirm_participant).grid(row=1, column=0, padx=5, pady=5)
ttk.Button(button_frame, text="View Participants", command=view_participants).grid(row=1, column=1, padx=5, pady=5)
ttk.Button(button_frame, text="Sort Participants", command=sort_participants).grid(row=1, column=2, padx=5, pady=5)

ttk.Button(button_frame, text="Activity History", command=show_activity_log).grid(row=2, column=1, pady=10)

output_frame = tk.Frame(app)
output_frame.pack(pady=10)

output_box = tk.Listbox(output_frame, width=60, height=12)
output_box.pack()

app.mainloop()
