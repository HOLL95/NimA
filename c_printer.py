
for string in ["kred","kox", "k0", "alpha","E0"]:
    for i in range(1, 7):
        print("double {1}_{0}=params.at(\"{1}_{0}\");".format(i, string))
switch={"1":"i", "2":"ii", "3":"iii", "4":"iv", "5":"v","6":"vi"}
for string in ["kp","kd"]:
    for i in range(1, 7):
        print("double {1}_{0}=params.at(\"{1}_{0}\");".format(switch[str(i)], string))    