import sqlite3
############################################################################
def creer_table_user():
    conn = sqlite3.connect('Sigunp.db')
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS Users")
    cur.execute("""CREATE TABLE Users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT,
                    prenom TEXT,
                    username TEXT,
                    password TEXT
                    );""")
    conn.close()
creer_table_user()
##########################################################################
def insert_user(name,prenom,username,password):
    conn = sqlite3.connect('Sigunp.db')
    cur = conn.cursor()
    cur.execute("""INSERT INTO Users
                (nom,prenom,username,password)
                VALUES
                (?,?,?,?)
                """,(name,prenom,username,password,))
    conn.commit()
##########################################################################
def connect_user(username,password):
    conn = sqlite3.connect('Sigunp.db')
    cur = conn.cursor()
    res = cur.execute(""" SELECT *FROM  Users WHERE username = ? and password = ?"""
                ,(username,password,))
    user =res.fetchall()
    conn.commit()
    return user
