import sys


Spice_mix = set()

Spice_mix.add("Chillies")
print(id(Spice_mix))
Spice_mix.add("Pepper")
print(id(Spice_mix))



# 139763698127360
# 139763698127360


#  both the address are same because they are keep on adding into the same varible pointing value 

print(sys.float_info)