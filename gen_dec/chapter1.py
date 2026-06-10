def scerve_chai():
  yield "Cup1 : Masala chai"
  yield "Cup2 : Oolang chai"
  yield "Cup3 : Ginger chai"


stall = scerve_chai()
print(stall)

# for cup in stall:
#   print(cup)


# Normal function 

def func():
    x = 10
    return x

func()
func()

""" 
Every time you call func():

A new local variable x is created.
The function runs.
The function returns.
The local variable x is destroyed.

So the state is not preserved between calls

"""


def gen():
    x = 10
    yield x

    x = x + 5
    yield x

g = gen()

# print(next(g))  # 10
# print(next(g))  # 15


def get_chai_gen():
    yield "Cup 1"
    yield "Cup 2"
    yield "Cup 3"

chai = get_chai_gen()
print(next(chai)) 
# Cup1

print(next(chai))
#Cup2

""" ➜  gen_dec git:(main) ✗ python3 chapter1.py
<generator object scerve_chai at 0x7f5554777ba0>
Cup 1
➜  gen_dec git:(main) ✗ python3 chapter1.py
<generator object scerve_chai at 0x7fcfa04f1ba0>
Cup 1
Cup 2 """