import tkinter as tk # create GUI application
from tkinter import ttk, messagebox, filedialog # use for diloges and styled widgets
from datetime import datetime


class StudentGradeCalculatorGUI: # Main GUI class
    def __init__(self, root):
        self.root = root
        self.root.title("Student Grade Calculator")
        self.root.geometry("800x700")
        self.root.configure(bg='#f0f0f0')

        # Data storage
        self.students = []

        self.setup_styles()
        self.setup_gui()

    def setup_styles(self):
        """Define colored button styles"""
        style = ttk.Style()
        style.configure("TButton", font=('Arial', 10, 'bold'), padding=6)

        style.configure("Add.TButton", background="#27ae60", foreground="black")
        style.map("Add.TButton",
                  background=[("active", "#2ecc71")])

        style.configure("Update.TButton", background="#2980b9", foreground="black")
        style.map("Update.TButton",
                  background=[("active", "#3498db")])

        style.configure("Delete.TButton", background="#c0392b", foreground="black")
        style.map("Delete.TButton",
                  background=[("active", "#e74c3c")])

        style.configure("Clear.TButton", background="#e67e22", foreground="black")
        style.map("Clear.TButton",
                  background=[("active", "#f39c12")])

        style.configure("Report.TButton", background="#1e8449", foreground="black")
        style.map("Report.TButton",
                  background=[("active", "#229954")])

        style.configure("AddRow.TButton", background="#bdc3c7", foreground="black")
        style.map("AddRow.TButton",
                  background=[("active", "#95a5a6")])

    def setup_gui(self):
        """Setup the main GUI layout"""
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        title_label = ttk.Label(main_frame,
                                text="STUDENT GRADE CALCULATOR",
                                font=('Arial', 16, 'bold'),
                                foreground='#2c3e50')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # === Student Info ===
        student_frame = ttk.LabelFrame(main_frame, text="Student Information", padding="10")
        student_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)

        ttk.Label(student_frame, text="Student ID:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.id_entry = ttk.Entry(student_frame, width=30, font=('Arial', 10))
        self.id_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)

        ttk.Label(student_frame, text="Student Name:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(student_frame, width=30, font=('Arial', 10))
        self.name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)

        # === Subject/Marks Table ===
        self.subjects_frame = ttk.LabelFrame(main_frame, text="Subjects and Marks (0-100)", padding="10")
        self.subjects_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)

        header = ttk.Frame(self.subjects_frame)
        header.grid(row=0, column=0, sticky=(tk.W, tk.E))
        ttk.Label(header, text="Subject", font=('Arial', 10, 'bold')).grid(row=0, column=0, padx=5)
        ttk.Label(header, text="Marks", font=('Arial', 10, 'bold')).grid(row=0, column=1, padx=5)

        self.rows_frame = ttk.Frame(self.subjects_frame)
        self.rows_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))

        self.subject_rows = []
        for _ in range(3):
            self.add_subject_row()

        add_row_btn = ttk.Button(self.subjects_frame, text="➕ Add Subject Row", style="AddRow.TButton",
                                 command=self.add_subject_row)
        add_row_btn.grid(row=2, column=0, pady=10)

        # === Action Buttons ===
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="Add Student", style="Add.TButton", command=self.add_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Update Student", style="Update.TButton", command=self.update_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete Selected", style="Delete.TButton", command=self.delete_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear All", style="Clear.TButton", command=self.clear_all).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Generate Report", style="Report.TButton", command=self.generate_report).pack(side=tk.LEFT, padx=5)

        # === Students List ===
        list_frame = ttk.LabelFrame(main_frame, text="Added Students", padding="10")
        list_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)

        columns = ('ID', 'Name', 'Average', 'Grade')
        self.students_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=8)
        for col in columns:
            self.students_tree.heading(col, text=col)
            self.students_tree.column(col, width=120)
        self.students_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.students_tree.yview)
        self.students_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

    def add_subject_row(self):#this is function to add subject row
        """Add a new subject/marks row"""
        row_frame = ttk.Frame(self.rows_frame)
        row_frame.pack(fill=tk.X, pady=3)

        subject_entry = ttk.Entry(row_frame, width=30)
        subject_entry.pack(side=tk.LEFT, padx=5)
        marks_entry = ttk.Entry(row_frame, width=10)
        marks_entry.pack(side=tk.LEFT, padx=5)

        remove_btn = ttk.Button(row_frame, text="❌", style="Delete.TButton",
                                command=lambda rf=row_frame: self.remove_subject_row(rf))
        remove_btn.pack(side=tk.LEFT, padx=5)

        self.subject_rows.append((row_frame, subject_entry, marks_entry))

    def removow(self, row_frame):#t
        """Remove a subject row"""
        for row in self.subject_rows:
            if row[0] == row_frame:
                row_e_subject_rframe.destroy()
                self.subject_rows.remove(row)
                break

    def validate_integer(self, value, min_val=0, max_val=100):
        try:
            num = int(value)
            return min_val <= num <= max_val
        except ValueError:
            return False

    def validate_name(self, name):
        return name.strip() != "" and all(c.isalpha() or c.isspace() for c in name)

    def validate_student_id(self, student_id, exclude_id=None):
        try:
            num = int(student_id)
            if num <= 0:
                return False
            if exclude_id:
                return not any(s['id'] == num for s in self.students if s['id'] != exclude_id)
            else:
                return not any(s['id'] == num for s in self.students)
        except ValueError:
            return False

    def calculate_grade(self, average): # Calculate grade based on average
        if average >= 80:
            return "A"
        elif average >= 70:
            return "B" 
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "F"

    def add_student(self): #add student function
        """Add a new student"""
        student_id = self.id_entry.get().strip()
        name = self.name_entry.get().strip()

        if not self.validate_student_id(student_id):
            messagebox.showerror("Error", "Invalid Student ID! Must be positive and unique.")
            return
        if not self.validate_name(name):
            messagebox.showerror("Error", "Invalid Name! Letters and spaces only.")
            return

        subjects = {}
        for _, subj_entry, mark_entry in self.subject_rows:
            subj = subj_entry.get().strip()
            mark = mark_entry.get().strip()
            if subj:
                if not self.validate_integer(mark):
                    messagebox.showerror("Error", f"Invalid mark for {subj}! Must be 0–100.")
                    return
                subjects[subj] = int(mark)

        if not subjects:
            messagebox.showerror("Error", "Enter at least one subject and mark.")
            return

        total = sum(subjects.values())
        avg = total / len(subjects)
        grade = self.calculate_grade(avg)

        student = { #this is the message that will be shown when student is added
            'id': int(student_id),
            'name': name,
            'subjects': subjects,
            'total': total,
            'average': avg,
            'grade': grade
        }
        self.students.append(student)
        self.refresh_tree()
        messagebox.showinfo("Success", f"Student {name} added successfully!")

    def update_student(self): #this is function to update student details
        selected = self.students_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a student to update.")
            return

        student_id = int(self.students_tree.item(selected[0], 'values')[0])
        existing = next((s for s in self.students if s['id'] == student_id), None)
        if not existing:
            messagebox.showerror("Error", "Student not found!")
            return

        name = self.name_entry.get().strip()
        if not self.validate_name(name):
            messagebox.showerror("Error", "Invalid Name!")
            return

        subjects = {}
        for _, subj_entry, mark_entry in self.subject_rows:
            subj = subj_entry.get().strip()
            mark = mark_entry.get().strip()
            if subj:
                if not self.validate_integer(mark):
                    messagebox.showerror("Error", f"Invalid mark for {subj}! Must be 0–100.")
                    return
                subjects[subj] = int(mark)

        if not subjects:
            messagebox.showerror("Error", "Enter at least one subject.")
            return

        total = sum(subjects.values())
        avg = total / len(subjects)
        grade = self.calculate_grade(avg)

        existing.update({'name': name, 'subjects': subjects, 'total': total, 'average': avg, 'grade': grade})
        self.refresh_tree()
        messagebox.showinfo("Success", f"Student {name} updated successfully!")

    def delete_student(self): #this is function to delete student details
        selected = self.students_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a student to delete.")
            return
        student_id = int(self.students_tree.item(selected[0], 'values')[0])
        self.students = [s for s in self.students if s['id'] != student_id]
        self.refresh_tree()
        messagebox.showinfo("Deleted", "Student deleted successfully!")

    def clear_all(self):#this is function to clear all student details we caan clear all details it need
        if not self.students:
            messagebox.showinfo("Info", "No data to clear.")
            return
        if messagebox.askyesno("Confirm", "Clear all student data?"):
            self.students.clear()
            self.refresh_tree()
            messagebox.showinfo("Cleared", "All data cleared!")

    def refresh_tree(self): #refresh the student details
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)
        for s in self.students:
            self.students_tree.insert('', tk.END, values=(s['id'], s['name'], f"{s['average']:.2f}", s['grade']))

    def generate_report(self):# Generate report function to save student details in a text file
        if not self.students:
            messagebox.showwarning("Warning", "No student data!")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Text files", "*.txt")])
        if not file_path:
            return
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write("STUDENT GRADE REPORT\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            for s in self.students:
                f.write(f"Student: {s['name']} (ID: {s['id']})\n")
                for sub, mark in s['subjects'].items():
                    f.write(f"  {sub}: {mark}/100\n")
                f.write(f"Average: {s['average']:.2f}%  Grade: {s['grade']}\n")
                f.write("-" * 40 + "\n")
        messagebox.showinfo("Success", f"Report saved to {file_path}")


def main():
    root = tk.Tk()
    app = StudentGradeCalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__": #this is main function call
    main()
