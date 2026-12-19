# if you can see this, im still working on the executer




# TO DO
# 
# uhhhhhhh
#
# some
# thing
#
#
#
#




# IMPORTS
import re
from unittest import skip



valid_commands = {
    "+",
    "-",
    "(",
    ")",
    "/",
    "\\", # 2 bc python
    "<",
    "≤",
    ">",
    "≥",
    "[",
    "]",
    "{",
    "}",
    "^",
    "'",
    ".",
    ","}
jumps = {}
loop_stack = []


code = input()

header_left = header_right = 0 # keeps both headers as 0 if none are found

if len(code) == 0:
    print("ERROR: no code")
    quit()

if code[0].isdecimal(): # if theres a header... this assumes that if the first character is a number it must be the header and not a comment
    match = re.match(r"^(\d+)\s+(\d+)(.*)$", code) # splits up the parts
    if match:
        header_left, header_right, code = match.groups()
        header_left = int(header_left)
        header_right = int(header_right)
    else:
        header_left=header_right=0

code = "".join(char for char in code if char in valid_commands) # removes comments

for i in range(len(code)):
    if code[i] == "[":
        loop_stack.append(("]", i)) # if the start of a pointer loop is found, push its inverse to the loop stack

    elif code[i] == "{":
        loop_stack.append(("}", i)) # same for memory loops

    elif code[i] == "]" or code[i] == "}": # if the end of a loop is found
        if len(loop_stack) == 0:
            print("ERROR: loop closed when none was opened")
            quit()

        expected_bracket, open_index = loop_stack.pop()

        if code[i] != expected_bracket:
            print("ERROR: mismatched brackets")
            quit()

        jumps[open_index] = i
        jumps[i] = open_index
if len(loop_stack)>0:
    print("ERROR: unclosed loop")
    quit()

code=list(code)


##################################################################
# atp code is a list of commands, ex: ["+",">"]

mode = 1 # 0 = numbers, 1 = unicode
t = [0,0,0,0,0] # tape
p = 3 #    ^ where the pointer is on the tape
b = [header_left,header_right] # how far each border is from the pointer
m = 0 # memory value
ip = 0 # tracks current command    

    
def bcheck(): (b[0] < 0 or b[1] < 0) and (print("ERROR: border location"), quit())


def inc():global t,p;t[p] += 1
def dec():global t,p;t[p]-=1

# shifting expands tape when the pointer gets near the edge
def sl():
    global t,p;p+=1
    if p+b[1]>=len(t):t.append(0)
def sr():
    global t,p
    if p-b[0]==0:t.insert(0,0)
    else:p-=1

def rr():global t,p,b;s=p-b[0];e=p+b[1];t[s:e+1]=[t[e]]+t[s:e]
def rl():global t,p,b;s=p-b[0];e=p+b[1];t[s:e+1]=t[s+1:e+1]+[t[s]]

# out can also expand the tape
def bli():global b;b[0]-=1;bcheck()
def blo():
    global p,b;b[0]+=1
    while p-b[0]<0:t.insert(0,0);p+=1
def bri():global b;b[1]-=1;bcheck()
def bro():
    global p,b;b[1]+=1
    while p+b[1]>=len(t):t.append(0)


def lpi():global ip;ip=jumps[ip] if t[p]<=0 else ip
def lpo():global ip;ip=jumps[ip] if t[p]>0 else ip

inv=False
memloops={}
inv_pair={"+": "-","-":"+","\\":"/","/":"\\","(":")",")":"(","<":">",">":"<","≤":"≥","≥":"≤"}

def lmi():
    global ip,m,inv,memloops
    if m == 0:ip=jumps[ip]
    else:
        memloops[ip]=[abs(m),m,inv]
        if m < 0:inv=not inv

def lmo():
    global ip,m,inv,memloops;open_idx=jumps[ip];lc,lm,prev_inv=memloops[open_idx];lc=lc-1+(abs(lm)-abs(m))
    if lc==0:inv=prev_inv;del memloops[open_idx]
    else:memloops[open_idx][0]=lc;ip=open_idx

def mw():global t,p,m;m=t[p]
def mz():global m;m=0

def in_():
    a=input()
    if not a: print("ERROR: no input");quit()
    if a[0]=="n":t[p]=(int(a[1:])+2**127)%2**128-2**127
    elif a[0]=="u":
        if len(a)!=2:print("ERROR: bad unicode input");quit()
        t[p]=ord(a[1])
def out():global t,p;print(t[p]) if mode==0 else print(chr(t[p]))




######## thanks friend for making most of this part (wtf is going on here :sob:)

x = {"+":"inc","-":"dec","/":"sl","\\":"sr","(":"rl",")":"rr","<":"bli","≤":"blo",">":"bri","≥":"bro","[":"lpi","]":"lpo","{":"lmi","}":"lmo","^":"mw","'":"mz",".":"out",",":"in_"}

# binds functions to dict
class bind(dict):
    def __getitem__(self,key:str)->None:
        if inv:key=inv_pair.get(key,key)
        (lambda fn:fn())(globals()[super().__getitem__(key)])
        
# bind for x
act = bind(x)

########

while ip<len(code):
    act[code[ip]]
    ip+=1