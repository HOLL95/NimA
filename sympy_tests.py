import sympy as sm
sm.init_printing(use_unicode=True)
def redox(number, E, RI):
    k=sm.symbols("k0_{0}".format(number))
    e= sm.symbols("E0_{0}".format(number))
    a=sm.symbols("alpha_{0}".format(number))
    return [k*sm.exp(-a*(E-e-RI)), k*sm.exp((1-a)*(E-e-RI))]#red, ox
def proton(num):
    switch={"1":"i", "2":"ii", "3":"iii", "4":"iv", "5":"v","6":"vi"}
    return [sm.symbols("kp_{0}".format(switch[str(num)])), sm.symbols("kd_{0}".format(switch[str(num)]))]#P, D

R, I, E=sm.symbols("R I E")
C, dE, gamma=sm.symbols("Cdl, dE, gamma")

rs=[redox(i+1, E, I*R) for i in range(0, 6)]
ps=[proton(i+1) for i in range(0, 6)]
q_syms="Q Q- Q2- QH+ QH22+ QH QH- QH21+ QH2"
splq=q_syms.split(" ")

qs=sm.symbols("Q Q- Q2- QH+ QH22+ QH QH- QH21+ QH2")

square_scheme=[
    [qs[0], qs[1], qs[2]],
    [qs[3], qs[5], qs[6]],
    [qs[4], qs[7], qs[8]]
]
equation_array=[
    [0 for x in range(0, 3)]
    for y in range(0, 3)
]
linkage_array=[
    ["" for x in range(0, 3)]
    for y in range(0, 3)
]
rows=len(square_scheme)
cols=len(square_scheme[0])
dedt={key:0 for key in splq}
print(dedt.keys())
"""
#redox idx 
 [0,0] [0,1] 0
 [0,1] [0,2] 1
 [1,0] [1,1] 2
 [1,1] [1,2] 3
 [2,0] [2,1] 4
 [2,1] [2,2] 5

pidx

[0,0] [1,0] 0
[0,1] [1,1] 1
[0,2] [1,2] 2
[1,0] [2,0] 3 
[1,1] [2,1] 4
[1,2] [2,2] 5 

"""
for i in range(0, rows):

    for j in range(0, cols):
        
        self_species=square_scheme[i][j]
        dei=(i*cols)+j
        if j-1>=0:#oxidation allowed
            ridx=(i*2)+j-1
            
            oxidised_species=square_scheme[i][j-1]
            #print(ridx, i*2, j-1, "oxidation", self_species, "->", oxidised_species)
            equation_array[i][j]-=self_species*rs[ridx][1]
            equation_array[i][j-1]+=self_species*rs[ridx][1]
            dedt[str(self_species)]-=self_species*rs[ridx][1]
        if j+1<cols:#reduction allowed
            ridx=(i*2)+j
            reduced_species=square_scheme[i][j+1]
            #print(ridx, i*2, j, "reduction", self_species, "->", reduced_species)
            equation_array[i][j]-=self_species*rs[ridx][0]
            equation_array[i][j+1]+=self_species*rs[ridx][0]
            dedt[str(self_species)]+=self_species*rs[ridx][0]
        if i-1>=0:#deprotonation allowed
            pidx=cols*(i-1)+j
            
            deproted=square_scheme[i-1][j]
            equation_array[i][j]-=self_species*ps[pidx][1]
            equation_array[i-1][j]+=self_species*ps[pidx][1]
        if i+1<rows: #protonation allowed
            pidx=(cols*i)+j
            proted=square_scheme[i+1][j]
            equation_array[i][j]-=self_species*ps[pidx][0]
            equation_array[i+1][j]+=self_species*ps[pidx][0]
qh2_subs=1
for elem in qs[:-1]:
    qh2_subs-=elem
#DONT FORGET TO EXLCUDE QH2
full_equation_set={}

for i in range(0, rows):
    for j in range(0, cols):
        dei=(i*cols)+j
        #print(equation_array[i][j], square_scheme[i][j])
        de_key=str(square_scheme[i][j])
        if dedt[de_key].has(qs[-1]):
            dedt[de_key]=dedt[de_key].subs(qs[-1], qh2_subs)
        if equation_array[i][j].has(qs[-1]) and square_scheme[i][j]!=qs[-1]:
            equation_array[i][j]=equation_array[i][j].subs(qs[-1], qh2_subs)
        
        #print(equation_array[i][j],  square_scheme[i][j])
       
        full_equation_set[de_key]=equation_array[i][j]
        
dedt=sum([dedt[x] for x in splq])

didt=1/R*dE+gamma/(C*R)*dedt-I/(C*R)

full_equation_list=[didt]+ [full_equation_set[x] for x in splq[:-1]]
full_symbol_list=[I]+list(qs[:-1])
print(full_symbol_list)
jacobian=[[0 for x in range(0, len(full_symbol_list))] for y in range(0, len(full_symbol_list))]
for i in range(0, len(full_equation_list)):
    for j in range(0, len(full_symbol_list)):
        jacobian[i][j]=sm.diff(full_equation_list[i], full_symbol_list[j])
        print("d{0}/d{1}".format(full_symbol_list[i], full_symbol_list[j]), f"IJth(J, {i+1}, {j+1})")
        #print(full_equation_list[i])
        #print(jacobian[i][j])
        #print("="*30)
        #print("d{0}/d{1}".format(full_symbol_list[i], full_symbol_list[j]), f"IJth(J, {i+1}, {j+1})")
        print(jacobian[i][j])
