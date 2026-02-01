# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
import pyperclip
def generate():
    import random
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    # password_list = []

    # for char in range(nr_letters):
    #   password_list.append(random.choice(letters))
    pass_letters =[random.choice(letters) for _ in range(nr_letters)]
    pass_symbols=[random.choice(symbols) for _ in range(nr_symbols)]
    pass_numbers=[random.choice(numbers) for _ in range(nr_numbers)]

    # for char in range(nr_symbols):
    #   password_list += random.choice(symbols)
    # pass_symbols = []
    #
    # for char in range(nr_numbers):
    #   password_list += random.choice(numbers)
    password_list = pass_letters + pass_symbols +pass_numbers
    random.shuffle(password_list)
    #
    # password = ""
    # for char in password_list:
    #   password += char

    password =" ".join(password_list)
    password_entry.insert(0,password)
    pyperclip.copy(password)

    # print(f"Your password is: {password}")

# ---------------------------- UI SETUP ------------------------------- #
from tkinter import *
from tkinter import messagebox


def save():

    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="oops", message= "please make sure you have all fields filled")
    else:

        is_ok = messagebox.askokcancel(title=website, message=f" this is {email}  and {password}")
        if is_ok:
            with open('data.txt' , 'a') as data_fle:
                data_fle.write(f"{website} | {email} | {password}\n")
                website_entry.delete(0,END)
                password_entry.delete(0,END)
                # email_entry.delete(0,END)

window =Tk()
window.title('Password manager')
window.config(padx=50, pady=50)
# window.minsize()

canvas = Canvas(height=200, width=200)

logo_img = PhotoImage(file="logo.png")
canvas.create_image(100,100,image=logo_img)
canvas.grid(column=1,row=0)

website_label = Label(text='Website :')
website_label.grid(column=0,row=1)

email_label = Label(text="Email/Username:")
email_label.grid(column=0,row=2)

password_label = Label(text='Password:')
password_label.grid(column=0,row=3)

website_entry = Entry(width=35)
website_entry.grid(column=1, row=1,columnspan=2)
website_entry.focus()

email_entry = Entry(width=35)
email_entry.grid(column=1,row=2,columnspan=2)
email_entry.insert(END,"testemail@gmail.com")
password_entry = Entry(width=21)
password_entry.grid(column=1, row=3)

generate_button = Button(text="Generate Password", command=generate)
generate_button.grid(row=3,column=2)

add_button = Button(text="Add", width=36, command=save)
add_button.grid(column=1, row=4,columnspan=2)
window.mainloop()