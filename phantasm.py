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


validCommands = {
    "+",
    "-",
    "(",
    ")",
    "/",
    "\\", # have to put 2 backslashes here bc python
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

loopStack = []

code = input()
headerLeft = headerRight = 0 # keeps both headers as 0 if none are found
if len(code) == 0: print("ERROR: no code") ; quit() # quits if there's no code
if code[0].isdecimal(): # if theres a header... this assumes that if the first character is a number it must be the header and not a comment
    match = re.match(r"^(\d+)\s+(\d+)(.*)$", code) # splits up the parts
    if match: headerLeft, headerRight, code = match.groups() ; headerLeft = int(headerLeft) ; headerRight = int(headerRight)
    else: headerLeft = headerRight = 0

code = "".join(char for char in code if char in validCommands) # removes comments

for i in range(len(code)):
    if code[i] == "[": loopStack.append("]") # if the start of a pointer loop is found, push its inverse to the loop stack
    if code[i] == "{": loopStack.append("}") # same for memory loops
    if code[i] == "]" or code[i] == "}": # if the end of a loop is found
        if len(loopStack) == 0: print("ERROR: loop closed when none was opened") ; quit()
        elif code[i] != loopStack.pop(): print("ERROR: mismatched brackets") ; quit()
if len(loopStack) > 0: print("ERROR: unclosed loop") ; quit() # quits if any loops are left open



code = [p for p in re.split(r"([\[\]{}])", code) if p] # splits code into sections seperated by loops






t = [0,0,0,0,0,0,0] # tape
p = 3 # where the pointer is on the tape
b = [2,2] # how far each border is from the pointer
m = 0 # memory value

def bcheck():
    global b
    if b[0]<0: print("ERROR: border location");quit()

# done
def inc():global t,p;t[p] += 1
def dec():global t,p;t[p]-=1

def sl():global p;p+=1
def sr():global p;p-=1



def bil():global b;b[0]-=1;bcheck()
def bol():global b;b[0]+=1;bcheck()
def bir():global b;b[1]-=1;bcheck()
def bor():global b;b[1]+=1;bcheck()
def mw():global t,p,m;m=t[p]
def mz():global m;m=0


# TO DO: RL, RR, LIP, LOP, LIM, LOM, IN, OUT


def in_():
    global p
    a=input()
    if a[0] == "n":p = int(a[1:])
#    if not 2**127-1 >= p:
#        p = -2**127 + (p - 2**127-1) >= -2**127: 
    elif a[0] == "u":
        if len(a)==2:p=ord(a[1])
        else:print("ERROR: bad unicode input");quit()
    else:print("ERROR: invalid input format");quit()


def out():
    ""
