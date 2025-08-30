from tkinter import *
import sqlite3 as sq
import math
import random

def createUserID():
    id = math.floor(random.randint(1111,9999))
    print(id)
    return id


con = sq.connect('users.db')
cursor = con.cursor()

def createTable():
    sql = '''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, uid INTEGER NOT NULL, name TEXT NOT NULL)'''
    cursor.execute(sql)
    con.commit()

def dropTable():
    sql = '''DROP TABLE users'''
    cursor.execute(sql)
    con.commit()

def addUser(name):
    sql = '''Insert INTO users(uid, name) VALUES(?,?)'''
    cursor.execute(sql, (createUserID(), name))
    con.commit()

def getUsers():
    sql = '''SELECT * FROM users'''
    cursor.execute(sql)
    rows = cursor.fetchall()
    print(rows)
    return rows

def deleteUserByName(name):
    sql = '''DELETE FROM users WHERE name=?'''
    cursor.execute(sql,(name,))
    con.commit()

def deleteUserById(id):
    sql = '''DELETE FROM users WHERE id=?'''
    cursor.execute(sql,(int(id),))
    con.commit()

def displayUsers():
    usersArr = getUsers()
    for widget in users_container.winfo_children():
        widget.destroy()
    for user in usersArr:
        Label(users_container, text=f'{user[0]}::{user[1]}::{user[2]}').pack()


def commandType(type):
    match type.lower():
        case 'add':
            addUser(user_search.get())
        case 'delete':
            deleteUserByName(user_search.get())
    displayUsers()


root = Tk()
root.title("Users DB")
root.geometry('400x700')

btns = {}
btns_arr = ['Add','Update','Delete','Search','Refresh']
# instructions
greeting_label = Label(root, text='Use the DB functions to CRUD users')
greeting_label.pack()

#output field
output_label = Label(root)
output_label.pack()
#input field
user_search = Entry(root)
user_search.pack()
#btn container
btns_container = Frame(root)
btns_container.pack()
#output container for DB
users_container = Frame(root)
users_container.pack()
#iterate and populate btns
for btn in btns_arr:
    def action(x = btn):
        return commandType(x)
    btns[btn] = Button(btns_container, text=btn, command=action)
    btns[btn].pack(side = 'left')

if __name__ == '__main__':
    createTable()
    getUsers()
    displayUsers()
   
    # MAINLOOP
    root.mainloop()
