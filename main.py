from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Library Management System")
root.geometry("400x300")

Label(root, text="Library Management System", font=("Arial", 16)).pack(pady=20)

Label(root, text="Book ID (RFID):").pack()
book_id = Entry(root)
book_id.pack()

def issue_book():
    if book_id.get() == "":
        messagebox.showerror("Error", "Enter Book ID")
    else:
        messagebox.showinfo("Success", "Book Issued Successfully")

def return_book():
    if book_id.get() == "":
        messagebox.showerror("Error", "Enter Book ID")
    else:
        messagebox.showinfo("Success", "Book Returned Successfully")

Button(root, text="Issue Book", width=15, command=issue_book).pack(pady=5)
Button(root, text="Return Book", width=15, command=return_book).pack(pady=5)

root.mainloop()
