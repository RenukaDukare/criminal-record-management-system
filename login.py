from tkinter import *
from tkinter import messagebox
import mysql.connector as connector
import criminal  # your criminal.py (should expose main())
from db_config import DB_CONFIG


def verify_credentials(username, password):
    """Return True if username/password match a row in users table, else False."""
    try:
        conn = connector.connect(**DB_CONFIG)
        cur = conn.cursor()
        # parameterized query to prevent injection
        cur.execute("SELECT username FROM users WHERE username=%s AND password=%s", (username, password))
        row = cur.fetchone()
        cur.close()
        conn.close()
        return row is not None
    except connector.Error as err:
        # Show DB-specific error to the user (useful while testing)
        messagebox.showerror("Database Error", f"{err}")
        return False
    except Exception as e:
        messagebox.showerror("Error", f"{e}")
        return False

def login():
    username = username_var.get().strip()
    password = password_var.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please enter both username and password.")
        return

    # verify against DB
    ok = verify_credentials(username, password)
    if ok:
        messagebox.showinfo("Login", "Login Successful")
        login_root.destroy()
        criminal.main()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

# --- Tkinter UI ---
login_root = Tk()
login_root.title("Login - Criminal Records Management System")
login_root.geometry("400x250")
login_root.resizable(False, False)

username_var = StringVar()
password_var = StringVar()

Label(login_root, text="CRMS Login", font=("Arial", 14, "bold"), fg="blue").pack(pady=10)
Label(login_root, text="Username").pack(pady=5)
Entry(login_root, textvariable=username_var, width=30).pack()
Label(login_root, text="Password").pack(pady=5)
Entry(login_root, textvariable=password_var, show='*', width=30).pack()
Button(login_root, text="Login", command=login, width=15, bg='blue', fg='white').pack(pady=20)

login_root.mainloop()
