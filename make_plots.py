import matplotlib
matplotlib.use('Agg') 
import matplotlib.pyplot as plt
from modules.fuzzy_model import build_fuzzy_system

v = build_fuzzy_system()
for name in ['temp', 'hr', 'spo2', 'gravite']:
    v[name].view()
    plt.savefig(f'{name}.png')
    plt.close()