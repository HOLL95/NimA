import numpy as np
from scipy.signal import decimate
import os
import matplotlib.pyplot as plt
import Surface_confined_inference as sci
loc="/home/henryll/Documents/Experimental_data/Ella/NimAInitial/"
dataloc=os.path.join(loc, "raw")
saveloc=os.path.join(loc, "joint")
files=os.listdir(dataloc)
nin_est={'E_start': -0.7978297818745519, 'E_reverse': -0.0009503308481235706, 'omega': 8.959323167800903, 'phase': 0, 'delta_E': 0.148865562777996, 'v': 0.029712172402529546},
nin_inf={'E_start': -0.7968002179079323, 'E_reverse': -0.00024887368977033475, 'omega': 8.959324175720589, 'phase': 0.007266353103522185, 'delta_E': 0.14889606188612375, 'v': 0.02967473830765907}
ninnin_est={'E_start': -0.8158409637934574, 'E_reverse': -0.00033665335584937006, 'omega': 98.92508387565613, 'phase': 0, 'delta_E': 0.14920471311154565, 'v': 0.03038200946522675},
ninnin_inf={'E_start': -0.7968556714358128, 'E_reverse': -0.00030036707980363175, 'omega': 98.92540878632974, 'phase': 6.283185307179585, 'delta_E': 0.14961290583887585, 'v': 0.029674945051275967}
for file in files:
    data=np.loadtxt(os.path.join(dataloc, file), delimiter=",", skiprows=1, encoding="utf-16")
    dec_amount=128
    new_time=data[::dec_amount, 0]#decimate(data[:,0], 13)
    new_current=data[::dec_amount, 1]#decimate(data[:,1], 13)
    pot =data[::dec_amount, 2]#decimate(data[:,2], 13)
    #plt.plot(new_time, pot)
    #plt.show()
    vals=sci.infer.get_input_parameters(new_time,pot,  new_current,"FTACV", plot_results=True, aliasing=1, runs=1)
    print(vals)