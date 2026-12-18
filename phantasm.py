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
valid_commands = {"+","-","(",")","/","\\","<","≤",">","≥","[","]","{","}","^","'",".",","}
loop_stack = []
code = input()
header_left = header_right = 0 # keeps both headers as 0 if none are found
if len(code) == 0: print("ERROR: no code") ; quit() # quits if there's no code
if code[0].isdecimal(): # if theres a header... this assumes that if the first character is a number it must be the header and not a comment
    match = re.match(r"^(\d+)\s+(\d+)(.*)$", code) # splits up the parts
    if match: header_left, header_right, code = match.groups() ; header_left = int(header_left) ; header_right = int(header_right)
    else: header_left = header_right = 0
code = "".join(char for char in code if char in valid_commands) # removes comments
for i in range(len(code)):
    if code[i] == "[": loop_stack.append("]") # if the start of a pointer loop is found, push its inverse to the loop stack
    if code[i] == "{": loop_stack.append("}") # same for memory loops
    if code[i] == "]" or code[i] == "}": # if the end of a loop is found
        if len(loop_stack) == 0: print("ERROR: loop closed when none was opened") ; quit()
        elif code[i] != loop_stack.pop(): print("ERROR: mismatched brackets") ; quit()
if len(loop_stack) > 0: print("ERROR: unclosed loop") ; quit() # quits if any loops are left open
code = list(code) # turns code into a list

##################################################################
# code is a list of commands, ex: ["+",">"]

mode = 0 # 0 = numbers, 1 = unicode
t = [0,1,2,3,4,5,6] # tape
p = 3 #    ^ where the pointer is on the tape
b = [header_left,header_right] # how far each border is from the pointer
m = 0 # memory value
    
def bcheck():
    global b
    if b[0]<0:print("ERROR: border location");quit()

def inc():global t,p;t[p] += 1
def dec():global t,p;t[p]-=1

def sl():global p;p+=1
def sr():global p;p-=1

def rr():global t,p,b;s=p-b[0];e=p+b[1];t[s:e+1]=[t[e]]+t[s:e]
def rl():global t,p,b;s=p-b[0];e=p+b[1];t[s:e+1]=t[s+1:e+1]+[t[s]]

def bil():global b;b[0]-=1;bcheck()
def bol():global b;b[0]+=1;bcheck()
def bir():global b;b[1]-=1;bcheck()
def bor():global b;b[1]+=1;bcheck()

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


# TO DO: LIP, LOP, LIM, LOM


def lip():
    global t,p
    if t[p]<=0:
        'jump forwards'

def lop():
    global t,p
    if t[p]>0:
        'loop back'

# need to give each memloop an id or something
def lim():
    if m!=0:
        ''
    else:'jump forwards'


def lom():
    ''

# lim
# loop in memory
# 



####
x = {"+":"inc","-":"dec","/":"sl","\\":"sr","(":"rl",")":"rr","<":"bil","≤":"bol",">":"bir","≥":"bor","[":"lip","]":"lop","{":"lim","}":"lom","^":"mw","'":"mz",".":"out",",":"in_"}

# binds functions to dict
class bind(dict):
    def __getitem__(self, key: str) -> None:
        (lambda fn: fn())(globals()[super().__getitem__(key)])
        
# bind for x
act = bind(x)

# run code
for i in range(len(code)):
    act[code[i]]
####
