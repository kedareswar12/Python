# Send data 

def anyfunction():
  print("HI")
  new_line = yield
  while True :
    print (f"New Line printed #{new_line}")
    yeild = new_line

page = anyfunction()
next(page)

page.send("2nd page")