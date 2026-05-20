a = 2
print(id(a))

a = 12
print(id(a))

# the id's are 

# 9788992
# 9789312 

a = set()
print(f"the id of a: {id(a)}")

a.add("ME")
a.add("Myself")

print(f"the id of a: {id(a)}")


# now you get as 

# the id of a: 140663447949824
# the id of a: 140663447949824


a = set()
print(f"the id of a: {id(a)}")
print(f"the id of a: {a}")


a.add("ME")
a.add("Myself")

print(f"the id of a: {a}")
print(f"the id of a: {id(a)}")

