#module
from tkinter import *
from tkinter import messagebox
from Database import *

#main_win
win = Tk()
win.title('Login Form')
win.geometry('400x350')
win.resizable(0,0)
p='pinck'
win.configure(bg='p')
data = Database('D:/users.db')

#admin_pass_win
def password():
    win.withdraw()
    pass_ = Toplevel()
    pass_.title('Enter Password')
    win.geometry('400x350')
    pass_.resizable(0,0)
    p='pinck'
    pass_.configure(bg='p')
    #==========
    def back():
        pass_.destroy()
        win.deiconify()

    def enter():
        password = ent_pass.get().strip()  
        if password == 'cita1383':
            pass_.withdraw()
            admin()
        else:
            messagebox.showerror('')
            pass_.destroy()
            win.deiconify()    
    #==========
    lbl_pass = Label(pass_,text='Admin Password:',
                     bg=c,
                     font='calibri 15 bold')
    lbl_pass.place(x=15 , y=150) 

    ent_pass = Entry(pass_,
                     width=15,font='calibri 14',
                     show='*')
    ent_pass.place(x=165, y=190)

    btn_back = Button(pass_,text='Back',
                       width=20,
                       font='calibri 18 bold',
                       command=back)
    btn_back.pack(side=BOTTOM,pady=5)

    btn_enter = Button(pass_,text='Enter',
                      width=20,
                      font='calibri 18 bold',
                      command=enter)
    btn_enter.pack(side=BOTTOM,pady=10)

#admin_win
def admin():
    new_win = Toplevel()
    new_win.title('Administrator Page')
    win.geometry('380x350')
    new_win.resizable(0,0)
    p='pinck'
    new_win.configure(bg='p')
    #============
    def show():
        lst_users.delete(0,END)
        records = data.show()
        for rec in records:
            lst_users.insert(END,f'-{rec}')

    def back():
        new_win.destroy()
        win.deiconify()        

    #============
    scb_x = Scrollbar(new_win,orient=VERTICAL)
    scb_x.place(height=164,x=355,y=5)
    lst_users = Listbox(new_win,width=50,height=10,
                        font='calibri 10 bold',
                        xscrollcommand=scb_x.set)
    lst_users.pack(anchor='nw' , pady=5)
    scb_x.config(command=lst_users.xview)
    #===========
    btn_back = Button(new_win,text='Back',
                        width=20,
                        font='calibri 18 bold',
                        command=back)
    btn_back.pack(side=BOTTOM , pady=20)

    btn_show = Button(new_win,text='Show All users',
                      width=20,
                      font='calibri 18 bold',
                      command=show)
    btn_show.pack(side=BOTTOM)


#functions
def clear():
    ent_name.delete(0,END)
    ent_lname.delete(0,END)
    ent_email.delete(0,END)
    ent_pass.delete(0,END)
def insert():
    name = ent_name.get().strip().capitalize()
    lname = ent_lname.get().strip().capitalize()
    email = ent_email.get().strip()
    password = ent_pass.get()
    if email == False or password == False:
        messagebox.showwarning('email and password not entered ')
        return
    if (any(p.isupper() for p in password) and
        any(p.islower() for p in password) and
        any(p in '!@#$%&*' for p in password)):
        messagebox.showinfo('Done',
                            f'Dear {name}/{lname}!\n\nYour information has been registered!')
        data.sginup(name,lname,email,password)
        clear()
        return
        
    else:
        messagebox.showerror('Password Error')   
        return 
def select():
    email= ent_email.get().strip()+'@email.com'
    password = ent_pass.get()
    record = data.sginin(email,password)
    if not email or not password:
        messagebox.showwarning('Error','eamail or password is not valid')
        return
    if record:
        for _ in record:
            messagebox.showinfo(f',{record[0]}/{record[1]}'
                            f' {record[0]}/{record[1]} welcome! :)')
            return

    else:
        messagebox.showwarning( 'the account does not exist')
        return
    



#labels
lbl_name = Label(win,text='Name:',
                 font='calibri 18 bold',
                 bg=p)
lbl_name.place(x=53 , y=15)

lbl_lname = Label(win,text='Lastname:',
                 font='calibri 18 bold',
                 bg=p)
lbl_lname.place(x=15 , y=60)

lbl_email = Label(win,text='Email:',
                 font='calibri 18 bold',
                 bg=p)
lbl_email.place(x=55 , y=108)

lbl_star_1 = Label(win,text='*',
                 font='calibri 18 bold',
                 bg=p,
                 fg='red')
lbl_star_1.place(x=123 , y=113)

lbl_pass = Label(win,text='Password:',
                 font='calibri 18 bold',
                 bg=p)
lbl_pass.place(x=15 , y=154)

lbl_star_2 = Label(win,text='*',
                 font='calibri 18 bold',
                 bg=p,
                 fg='red')
lbl_star_2.place(x=123 , y=158)

#entries
ent_name = Entry(win,font='calibri 14',
                 width=15)
ent_name.place(x=150 , y=17)

ent_lname = Entry(win,font='calibri 14',
                 width=15)
ent_lname.place(x=150 , y=64)

ent_email = Entry(win,font='calibri 14',
                 width=15)
ent_email.place(x=150 , y=111)
lbl_fix_email = Label(win,text='@email.com',
                      fg='black',bg=p,
                      font='calibri 13 bold')
lbl_fix_email.place(x=305 , y=113)

ent_pass = Entry(win,font='calibri 14',
                 width=15,
                 show='*')
ent_pass.place(x=150 , y=158)

#buttons
btn_select= Button(win,text='Sign In',
                    width=15,
                    font='calibri 14 bold',
                    command=select)
btn_select.place(x=20 , y=230)

btn_insert = Button(win,text='Sign Up',
                    width=15,
                    font='calibri 14 bold',
                    command=insert)
btn_insert.place(x=220 , y=230)

btn_admin = Button(win,text='Admin',
                    width=15,
                    font='calibri 14 bold',
                    command=password)
btn_admin.place(x=120 , y=290)



win.mainloop()