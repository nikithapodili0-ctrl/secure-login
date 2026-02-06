import hashlib
import sqlite3

db = sqlite3.connect("users.db")
cur = db.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS users(
    username TEXT,
    password TEXT
)""")

def hash_pwd(p):
    return hashlib.sha256(p.encode()).hexdigest()

def register():
    u = input("username: ")
    p = input("password: ")

    cur.execute("INSERT INTO users VALUES (?,?)",
                (u, hash_pwd(p)))
    db.commit()
    print("Registered!")

def login():
    u = input("username: ")
    p = hash_pwd(input("password: "))

    cur.execute("SELECT * FROM users WHERE username=? AND password=?",(u,p))
    if cur.fetchone():
        print("Login success")
    else:
        print("Invalid credentials")

print("1.Register  2.Login")
ch = input()

if ch=="1":
    register()
else:
    login()
