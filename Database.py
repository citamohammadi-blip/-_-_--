import sqlite3
from tkinter import messagebox
class Database:
    def __init__(self,db_address:str):
        self.con = sqlite3.connect(db_address)
        self.cur = self.con.cursor()
        self.cur.execute('''CREATE TABLE IF NOT EXISTS Users 
                         (Name TEXT , Lastname TEXT , Email TEXT PRIMARY KEY , Password TEXT)''')
        self.con.commit()

    def insert(self,name:str,lname:str,email:str,password:str):
        try:
            self.cur.execute('''INSERT INTO Users VALUES
                            (?,?,?,?)''',(name,lname,email+'@email.com',password))    
            self.con.commit()
            return 'succssesful'
        except Exception as e:
            return messagebox.showerror('Error',
                                        f'{e}')
            
            
            
    def show(self):
        self.cur.execute('SELECT * FROM Users')
        records = self.cur.fetchall()
        return records

    def select(self,email:str,password:str):
        self.cur.execute('SELECT * FROM Users WHERE Email=? and Password=?',
    
                         (email,password))
        record = self.cur.fetchone()
        return record  
    
    
class email(Database):
    def email(self,name,password,email):
        self.name = name
        self.password = password
        self.emaill = email
    
        return messagebox.showinfo(f'{self.name},s Info',
                                   f'email: {self.emaill}@email.com\nPassword: {self.password}')