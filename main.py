import tkinter as tk
from tkinter import messagebox
import supabase
import hashlib as h
import colorama
from colorama import Fore, Style
def auth(username,mail,password,label1):
    try:
        hashpass = h.sha512(password.encode()).hexdigest()
        response = (client.table("auth").insert({"username": username, "email": mail, "password": hashpass}).execute())
        messagebox.showinfo("Success!","Signed Up Successfully!")
        label1.config(text="Signed Up Successfully!")
    except:
        messagebox.showwarning("Warning","Failed to Sign Up! Please retry later.")
        label1.config(text="Failed to signup!Please Try Again")

    

def main():
    root = tk.Tk()
    root.title("authDB")
    root.geometry("720x550")
    root.resizable(False,False)

    def signup():
        root.destroy()
        signup = tk.Tk()
        signup.title("authDB")
        signup.geometry("720x550")
        signup.resizable(False,False)
        title = tk.Label(signup,text="Signup!")
        def signup_button():
            global user
            global rawpass
            global gmail
            gmail = email.get()
            user = username.get()
            rawpass = password.get()
            if not user or not rawpass or not email:
                messagebox.showwarning("Warning","The text fields are empty!")
                return
            label1.config(text="signing up...")
            auth(user,gmail,rawpass,label1)
            return user, rawpass
            

        
        frame1 = tk.Frame(signup)
        frame1.pack(pady=20)
        title2 = tk.Label(frame1,text="username:").pack(padx=5,side="left")
        username = tk.Entry(frame1,width=35)
        username.pack(padx=35,side="left")

        frame3 = tk.Frame(signup)
        frame3.pack(pady=20)
        title3 = tk.Label(frame3,text="email:").pack(padx=5,side="left")
        email = tk.Entry(frame3,width=35)
        email.pack(padx=35,side="left")


        frame2 = tk.Frame(signup)
        frame2.pack(pady=20)
        title1 = tk.Label(frame2,text="password:").pack(padx=5,side="left")
        password = tk.Entry(frame2,width=35,show="*")
        password.pack(padx=35,side="left")

        
        
        button1 = tk.Button(signup,text="signup!",command=signup_button)
        button1.pack(pady=10)

        label1 = tk.Label(signup,text="")
        label1.pack(pady=10)
        def goback():
            signup.destroy()
            main()
        button2 = tk.Button(signup,text="Go back",command=goback)
        button2.pack(pady=10)

        


        
        

        signup.mainloop()



    title = tk.Label(root, text="Welcome to AuthDB")
    title.pack(pady=10)
    button1 = tk.Button(root,text="Signup",command=signup)

    
    button1.pack(pady=20)
    root.mainloop()

try:
    url = input(Fore.GREEN+Style.BRIGHT+"enter supabase url:")
    key = input(Fore.CYAN+Style.BRIGHT+"Enter supabase API KEY(must be secret key and not public):")
    client = supabase.create_client(url,key)
    print(client)
    response = (client.table("verify").select("*").execute())
    print(response)
    messagebox.showinfo("Success","Successfully Connected to Servers")
    main()
except:
    messagebox.showwarning("Warning","Failed to Connect to Servers")
