

from pathlib import Path

import os

def createfile():
    try:
        name = input("Tell your file name :- ")
        path = Path(name)
        if not path.exists():
            with open(path,"w") as fs:
                data = input("What you want to write:- ")
                fs.write(data)
            
            print("File created successfuly.")
        
        else:
            print("File name already exsist.")

    except Exception as err:
        print(f"An error occured as {err}")

def readfile():
    try:
        name = input("Enter Your file name:- ")
        path = Path(name)
        if path.exists():
            with open(path,"r") as fs:
                content = fs.read()
                print(content)
        else:
            print("No such a file exists")
    except Exception as err:
        print(f"An error occured as {err}")

def updatefile():
    try:
        name = input("Enter Your File name:- ")
        path = Path(name)
        if path.exists():
            with open(path,"a") as fs:
                data = input("What do you want to append:- ")
                fs.write("\n" + data)

            print(" Text Successfuly appending")
    except Exception as err:
        print(f"An error occured as {err}")

def deletefile():
    try:
        name = input("Enter Your file name:- ")
        path = Path(name)
        if path.exists():
            path.unlink()
            print("Your file is successfuly deleted")
        else:
            print("This file is not exists")
    except Exception as err:
        print(f"An error occured as {err}")
print("Press 1 for Creating a file :- ")
print("Press 2 for Reading a file :- ")
print("Press 3 for Updating a file :- ")
print("Press 4 for Deleting a file :- ")

x = int(input("\nEnter Your Response :- "))

if x == 1:
    createfile()

if x == 2:
    readfile()

if x == 3:
    updatefile()

if x == 4:
    deletefile()