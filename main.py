# Create a user registration form with Tkinter! Students will learn to build a login interface
#  with text input fields, password masking, button functionality, and message display.
#  Perfect for understanding form creation and user interaction in GUI applications.


import tkinter as tk
window=tk.Tk()
window.title("Login Application")
window.geometry("400x300")
label=tk.Label(window,text="login")
label.pack(pady=20)
username=tk.Label(window,text="username")
username.pack()
entry_user=tk.Entry(window,width=30)
entry_user.pack(pady=5)
password=tk.Label(window,text="password")
password.pack()
entry_pass=tk.Entry(window,width=30,show="*")
entry_pass.pack(pady=5)
btn=tk.Button(window,text="Login",width=15)
btn.pack(pady=20)
window.mainloop()


