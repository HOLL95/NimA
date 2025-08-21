import Surface_confined_inference as sci
import sys
import matplotlib.pyplot as plt
import numpy as np
inputs={
        "E_start": -0.4,
        "E_reverse": 0.5,
        "omega": 10,
        "delta_E": 0.10,
        "area": 0.07,
        "Temp": 298,
        "N_elec": 1,
        "phase":0,
        "Surface_coverage": 1e-10,
        "v": 25e-3,
    }
ftv = sci.SingleExperiment(
    "FTACV",
    inputs,
    parallel_cpu=8,
    model="square_scheme"
)
ftv.fixed_parameters={
    'E0_1': 0.25,
    'k0_1': 40,
    'alpha_1': 0.5,
    'kp_i':0.1,
    'kd_i':0.2,
    'E0_2': -0.2,
    'k0_2': 0,
    'alpha_2': 0.5,
    'kp_ii':0.2,
    'kd_ii':0.1,
    'E0_3': 0.25,
    'k0_3': 100,
    'alpha_3': 0.5,
    'kp_iii':0.4,
    'kd_iii':5,
    'E0_4':-0.2,
    'k0_4': 100,
    'alpha_4': 0.5,
    'kp_iv':4,
    'kd_iv':2,
    'E0_5': -0.1,
    'k0_5': 10,
    'alpha_5': 0.5,
    'kp_v':5,
    'kd_v':0.25,
    'E0_6': 0,
    'k0_6': 100,
    'alpha_6': 0.5,
    'kp_vi':0.45,
    'kd_vi':0.6,
    "Cdl":1e-4,
    "gamma":1e-10,
    "Ru":100,
    "phase":0
}


ftv.GH_quadrature=True
ftv.optim_list = []
nondim_t = ftv.calculate_times(sampling_factor=200, dimensional=False)
dim_t = ftv.dim_t(nondim_t)

voltage=ftv.get_voltage(dim_t)
dc_voltage=ftv.get_voltage(dim_t, 
                        input_parameters={key:inputs[key]if key!="delta_E" else 0 for key in inputs.keys()},
                        )
current = ftv.dim_i(ftv.simulate([],nondim_t, ))
plt.plot(current)
plt.show()
