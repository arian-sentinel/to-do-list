import re 
import os
import json
from time import sleep
User=os.environ["USERNAME"]
def write(username,work=None,do=None):
    if work==None and do==None:
        work=[]
        do=[]
    w=open(f"c://Users/{username}/Desktop/Remaining tasks.json","w")
    w.write("")
    w.close()
    w=open(f"c://Users/{username}/Desktop/Remaining tasks.json","w")
    j=json.dumps(work,indent=4)
    w.write(j)
    w.close()
    d=open(f"c://Users/{username}/Desktop/Completed Tasks.json","w")
    d.write("")
    d.close()
    d=open(f"c://Users/{username}/Desktop/Completed Tasks.json","w")
    j=json.dumps(do,indent=4)
    d.write(j)
    d.close()
def read(username):
    try:
        w=open(f"c://Users/{username}/Desktop/Remaining tasks.json","r")
        d=open(f"c://Users/{username}/Desktop/Completed Tasks.json","r")
        w=w.read()
        w=json.loads(w)
        d=d.read()
        d=json.loads(d)
    except:
        w=[]
        d=[]
    return(w,d)


class to_do_work:
    def __init__(self,w,d):
        self.work=w
        self.do=d
    def add(self,a):
        b=int(input("pls input yor work level: "))
        self.work.append(f"{a}|{b}")
    def delete(self,a):
        for i in self.work:
            pattern=re.search(a,i)
            if pattern:
                self.work.remove(i)
    def show(self):
        print(f"your remaining tasks->{self.work}")
        print(f"your complete tasks->{self.do}")
    def check(self,a):
        for i in self.work:
            pattern=re.search(a,i)
            if pattern:
                self.do.append(i)
                self.work.remove(i)
            else:
                pass
    def edit(self,a):
        b=input("pls enter your work: ")
        c=input("pls enter your work level: ")
        for i in range(len(self.work)):
            pattern=re.search(a,self.work[i])
            if pattern:
                self.work[i]=(f"{b}|{c}")
w,d=read(User)
note=to_do_work(w,d)
print('''welcome to to-do-list
      here you function numbers:
      1.add task
      2.show tasks
      3.finish tasks
      4.delet tasks
      5.edit tasks
      6.exit from app
      if you want to go back at any step pls type exit()
      remember if you want to exit from app pls back at any step and then exit from app''')
while True:
    c=int(input("pls enter your function number: "))
    if c==1:
        while True:
            a=input("pls enter your work: ")
            if a=="exit()":
                break
            else:
                note.add(a)
    elif c==2:
            note.show()
    elif c==3:
        while True:
            note.show()
            a=input("pls enter your work: ")
            if a=="exit()":
                break
            else:                
                note.check(a)
    elif c==4:
        while True:
            note.show()
            a=input("pls enter your work: ")
            if a=="exit()":
                break
            else:
                note.delete(a)
    elif c==5:
        while True:
            note.show()
            a=input("pls enter your work: ")
            if a=="exit()":
                break
            else:
                note.edit(a)
    elif c==6:
        print("Please stay on the page until OK is displayed.")
        sleep(4)
        write(User,note.work,note.do)
        print("OK")
        sleep(1)
        break
    else:
        print("enter a valid number")