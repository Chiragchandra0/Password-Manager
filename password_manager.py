from cryptography.fernet import Fernet  #this is a module used for encryption of the password that we store in the txt file.

'''def write_key():
    key=Fernet.generate_key()
    with open("key.key","wb") as key_file:
        key_file.write(key)'''

def load_key():
    file=open('key.key','rb')
    key=file.read()
    file.close()
    return key

def view():
    print("Here are your passwords.")
    with open("passwords.txt","r") as f:
        for line in f.readlines():
            data=line.rstrip()
            user,passw = data.split("|") 
            print("User: ",user,"::", "Password: ",fer.decrypt(passw.encode()).decode())

def add():
    name=input("enter the name: ")
    pwd=input("password: ")
    with open('passwords.txt',"a") as f:
        f.write(name + "|" + (fer.encrypt(pwd.encode()).decode()) +"\n")


mst_pwd=input("what is the master password? ").lower()
key=load_key()+ mst_pwd.encode()
fer=Fernet(key)
if(mst_pwd == "qwerty"):
    
    while True:
        mode= input("would you like to add new password or view existing ones(view, add)? or press q to quit.").lower()
        if mode == "q":
            quit()
        if mode=="view":
            view()
        elif mode=="add":
            add()
        else:
            print("invalid mode.!")
            break
else:
    print("invalid master password")