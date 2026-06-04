x = "awesome"                     #Global Variable
def myfunc():
  print("Python is " + x)
myfunc()

x = "awesome"                     #Global Keyword
def myfunc():
  x = "fantastic"
  print("Python is " + x)
myfunc()
print("Python is " + x)

def myfunc():                    #Global Keyword to Change Global Variable
    global x
    x = "nice"
myfunc()
print("Python is " + x)