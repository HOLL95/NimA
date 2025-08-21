import numpy as np
from scipy.signal import decimate
import os
import matplotlib.pyplot as plt
loc="/home/henryll/Documents/Experimental_data/Ella/NimAInitial/"
dataloc=os.path.join(loc, "raw")
saveloc=os.path.join(loc, "joint")
files=os.listdir(dataloc)
for file in files:
    data=np.loadtxt(os.path.join(dataloc, file), delimiter=",", skiprows=1, encoding="utf-16")
    new_time=decimate(data[:,0], 13)
    new_current=decimate(data[:,1], 13)
    new_set=np.column_stack((new_time, new_current))
    new_name=file.split(".")[0]+".txt"
    np.savetxt(os.path.join(saveloc, new_name), new_set)
    plt.plot(new_time, new_current)
    plt.show()