from tkinter import *
from tkinter import messagebox
import sqlite3
import bcrypt
import dboard
import signup

def signin_page():
    global window, user, code

    window = Tk()
    window.title('Sign In - GameVerse')
    window.geometry('925x500+300+200')
    window.configure(bg="#4b0082")

    frame = Frame(window, width=350, height=400, bg='#7b1fa2', highlightbackground="black", highlightthickness=2)
    frame.pack(pady=50)

    Label(frame, text='Sign In\nGameVerse', fg='white', bg='#7b1fa2', font=('Arial Black', 20, 'bold')).place(relx=0.5, y=20, anchor='n')

    def user_enter(e):
        if user.get() == "Username":
            user.delete(0, END)

    def user_leave(e):
        if user.get() == "":
            user.insert(0, "Username")

    user = Entry(frame, width=25, fg="white", border=0, bg="#7b1fa2", font=('Microsoft YaHei UI Light', 11, 'bold'))
    user.place(x=30, y=100)
    user.insert(0, 'Username')
    user.bind('<FocusIn>', user_enter)
    user.bind('<FocusOut>', user_leave)
    Frame(frame, width=295, height=2, bg='black').place(x=25, y=127)

    def pass_enter(e):
        code.delete(0, END)
        code.config(show="*")

    def pass_leave(e):
        if code.get() == "":
            code.insert(0, 'Password')
            code.config(show="")

    code = Entry(frame, width=25, fg='white', border=0, bg="#7b1fa2", font=('Microsoft YaHei UI Light', 11, 'bold'))
    code.place(x=30, y=160)
    code.insert(0, 'Password')
    code.bind('<FocusIn>', pass_enter)
    code.bind('<FocusOut>', pass_leave)
    Frame(frame, width=295, height=2, bg='black').place(x=25, y=187)

    def login_user():
        username = user.get()
        password = code.get()
        if username == "Username" or password == "Password":
            messagebox.showerror("Error", "Please fill all fields")
            return
        conn = sqlite3.connect("game_db.db")
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
        result = cursor.fetchone()
        conn.close()
        if result and bcrypt.checkpw(password.encode('utf-8'), result[0]):
            window.destroy()
            dboard.videogame_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password")

    Button(frame, width=28, pady=7, text='Sign In', bg='#4a148c', fg='white',
           font=('Microsoft YaHei UI Light', 11, 'bold'), cursor='hand2', border=0,
           command=login_user).place(x=30, y=220)

    Label(frame, text="Don't have an account?", fg="white", bg='#7b1fa2', font=('Microsoft YaHei UI Light', 11, 'bold')).place(x=50, y=280)

    Button(frame, width=6, text="Sign Up", border=0, bg='#7b1fa2',
           font=('Microsoft YaHei UI Light', 11, 'bold'), cursor='hand2', fg='white',
           command=lambda: [window.destroy(), signup.signup_page()]).place(x=220, y=280)

    window.mainloop()

if __name__ == "__main__":
    signin_page()
