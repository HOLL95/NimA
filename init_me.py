import numpy as np
from scipy.signal import decimate
import os
import matplotlib.pyplot as plt
import Surface_confined_inference as sci
loc="/home/henryll/Documents/Experimental_data/Ella/NimAInitial/"
dataloc=os.path.join(loc, "raw")
saveloc=os.path.join(loc, "joint")
files=os.listdir(dataloc)
nin_inf={'E_start': -0.7968002179079323, 'E_reverse': -0.00024887368977033475, 'omega': 8.959324175720589, 'phase': 0.007266353103522185, 'delta_E': 0.14889606188612375, 'v': 0.02967473830765907}
ninnin_inf={'E_start': -0.7968556714358128, 'E_reverse': -0.00030036707980363175, 'omega': 98.92540878632974, 'phase': 6.283185307179585, 'delta_E': 0.14961290583887585, 'v': 0.029674945051275967}
dictionary_list=[nin_inf, ninnin_inf]
FT_options=dict(Fourier_fitting=True,
                Fourier_window="hanning",
                top_hat_width=0.25,
                Fourier_function="abs",
                Fourier_harmonics=list(range(3, 10)), 
                model="square_scheme",
                optim_list=['E0_1', 'k0_1',  'kp_i', 'kd_i', 'E0_2', 'k0_2', 'kp_ii', 'kd_ii', 'E0_3', 'k0_3',  'kp_iii', 'kd_iii', 'E0_4', 'k0_4', 'kp_iv', 'kd_iv', 'E0_5', 'k0_5',  'kp_v', 'kd_v', 'E0_6', 'k0_6', 'kp_vi', 'kd_vi', 'Cdl', 'gamma', 'Ru'])

boundaries={}
for key in FT_options["optim_list"]:
    if "E0" in key:
        boundaries[key]=[-0.7, 0]
    elif "k0" in key:
        boundaries[key]=[1, 1e4]
    elif "kp" in key or "kd" in key:
        boundaries[key]=[0, 1000]
boundaries["Cdl"]=[1e-5, 1e-3]
boundaries["gamma"]=[1e-11, 1e-9]
boundaries["Ru"]=[0.1, 1000]

labels=["9_Hz", "99_Hz"]
common={
    "Temp":298, 
    "N_elec":1,
    "area":0.036,
    "Surface_coverage":1e-10

}
fixed_params={
    "alpha_{0}".format(i+1):0.5 for i in range(0, 6)
}
experiments_dict={}
for i in range(0, len(labels)):
    experiments_dict=sci.construct_experimental_dictionary(experiments_dict, 
            {
            **{"Parameters":dictionary_list[i]}, 
            **{"Options":FT_options}, 
            "Zero_params":"random",
            "fixed_parameters":fixed_params
            }, 
            "FTACV", labels[i])
v=sci.MultiExperiment(experiments_dict, common=common,normalise=True, boundaries=boundaries,)

v.group_list=[
           {"experiment":"FTACV",  "type":"ts", "numeric":{"Hz":{"lesser":10}}, "scaling":{"divide":["omega", "delta_E"]}},
           {"experiment":"FTACV", "type":"ft", "numeric":{"Hz":{"lesser":10}}, "scaling":{"divide":["omega", "delta_E"]}}, 
            {"experiment":"FTACV", "type":"ts", "numeric":{"Hz":{"equals":99},}, "scaling":{"divide":["omega", "delta_E"]}},
            {"experiment":"FTACV", "type":"ft", "numeric":{"Hz":{"equals":99}}, "scaling":{"divide":["omega", "delta_E"]}},
 ]
#grouped_params={x:[range(0, 4), range(4, 6)] for x in ["E0_std","gamma"]}
#v.seperated_parameters=grouped_params

fileloc="/home/henryll/Documents/Experimental_data/Ella/NimAInitial/joint"
files=[os.path.join(fileloc, x) for x in os.listdir(fileloc)]
v.file_list=files
v.save_class("NimA_initial", include_data=True)