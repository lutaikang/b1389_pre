import numpy as np
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

ZOOM = 0.9
t_between_updates_ms = 1000
graph_min_timesteps = 10
organism_size_scale = 2e-2
sim_bg_hex = '#888888'
graph_bg_hex = '#ffffff'

# ecosystem creation from stats - allows for complex food-chains and cannibalism/violence with probabilities attached (p_ab= probability a eaten by b)
ecosys_constructor = {
    'eco_species_constructor': [
        (500, {'species': 0, 'size': 0.01, 'litter_size':   1, 'reproductive_propensity': 0.250, 'metabolism': 0.000, 'starve_level': 0.00,
         'plant':  True, 'food_chain': [0.00, 0.90, 0.80, 0.00, 0.00, 0.90], 'name': 'Plant', 'colour': 'lightgreen'}),
        (100, {'species': 1, 'size': 0.01, 'litter_size':  15, 'reproductive_propensity': 0.125, 'metabolism': 0.050,
               'starve_level': 0.00, 'plant': False, 'food_chain': [0.00, 0.30, 0.95, 0.00, 0.00, 0.30], 'name': 'Bug', 'colour': 'brown'}),
        (50, {'species': 2, 'size': 0.30, 'litter_size':   4, 'reproductive_propensity': 0.350, 'metabolism': 0.150,
              'starve_level': 0.00, 'plant': False, 'food_chain': [0.00, 0.00, 0.01, 0.50, 0.40, 0.00], 'name': 'Prey', 'colour': 'yellow'}),
        (50, {'species': 3, 'size': 0.60, 'litter_size':   2, 'reproductive_propensity': 0.500, 'metabolism': 0.100, 'starve_level': 0.00,
              'plant': False, 'food_chain': [0.00, 0.00, 0.00, 0.04, 0.40, 0.00], 'name': 'Lesser Predator', 'colour': 'magenta'}),
        (50, {'species': 4, 'size': 0.80, 'litter_size':   1, 'reproductive_propensity': 0.500, 'metabolism': 0.080, 'starve_level': 0.00,
              'plant': False, 'food_chain': [0.00, 0.00, 0.00, 0.01, 0.04, 0.00], 'name': 'Greater Predator', 'colour': 'red'}),
        (100, {'species': 5, 'size': 0.01, 'litter_size':   2, 'reproductive_propensity': 0.125, 'metabolism': 0.075,
               'starve_level': 0.00, 'plant': False, 'food_chain': [0.00, 0.30, 0.95, 0.00, 0.00, 0.30], 'name': 'Insect', 'colour': 'orange'}),
    ],
    'step_of_env_size': 32,
    'step_proximity': 1,
    'reproduce_steps': 8,
    'env_size': 512
}
