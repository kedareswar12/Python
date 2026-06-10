# Infinte Generators 

# used in streams and constnat logs etc.
# be careful it can drain your memeory 


def infinite_chai():
  count =1
  while True :
    yield f"Refil #{count}"
    count = count +1

refill = infinite_chai()
user2= infinite_chai()

for _ in range(5):
  print(next(refill))


for _ in range(6):
  print(next(user2))



# Write a generator function called square_generator(n) that yields the squares of numbers from 1 to n.
# def  square_gen(n):
#   value = 1
#   while value<=n:
#     yield f"squared value #{value* value}"
#     value = value + 1

# result = square_gen(5)
# # print(next(result))
# for _ in result :
#   print(next(result))

def square_gen(n):
    value = 1
    while value <= n:
        yield f"squared value #{value * value}"
        value += 1

result = square_gen(5)

for value in result:
    print(value)