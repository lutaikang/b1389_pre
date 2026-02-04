from . import params as pm
from . import ecobuild as eb
import numpy as np
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

class Simulation:
    def __init__(self, master, eco_env):
        self.master = master
        self.eco_env = eco_env
        self.colours=[_[1]['colour'] for _ in self.eco_env.eco_species_constructor]

        self.population_stats=(np.nan*np.ones(shape=(pm.graph_min_timesteps,len(eco_env.eco_species_constructor)))).tolist()

        self.fig, self.axs = plt.subplots(2,1)

        plt.gca().set_prop_cycle(color=self.colours)
        population_t_now=np.array([eb.Organism.get_species_count(spc) for spc in range(eco_env.num_of_species)])
        self.pstats_plots_pie = self.axs[0].pie(population_t_now,
                                                textprops={'fontsize': 6},
                                                labels=[f"{_[1]['name']} ({population_t_now[_[1]['species']]/np.sum(population_t_now):.2%})"
                                                        for _ in self.eco_env.eco_species_constructor],
                                                colors=self.colours)
        self.pstats_plots_plot = self.axs[1].plot(np.ones_like(population_t_now)*np.nan)


        self.canvas = tk.Canvas(self.master, width=eb.ecosys.env_size, height=eb.ecosys.env_size,bg=pm.sim_bg_hex)
        self.graph_canvas = tk.Canvas(self.master, width=eb.ecosys.env_size, height=eb.ecosys.env_size,bg=pm.graph_bg_hex)
        self.canvas.pack(side=tk.LEFT,fill=tk.BOTH)
        self.graph_canvas.pack(side=tk.RIGHT,fill=tk.BOTH)
        
        self.graph=FigureCanvasTkAgg(self.fig, master=self.graph_canvas)
        self.graph.draw()
        self.graph.get_tk_widget().pack(fill=tk.BOTH, expand=False)

        self.info_label = tk.Label(self.master, text="")
        self.info_label.pack()
        self.energy_label = tk.Label(self.master, text="")
        self.energy_label.pack()
        self.update(0.1)

    def update(self, dt):
        # update ecosystem state
        eb.Organism.update(self.eco_env)

        # update graphs
        if self.eco_env.t>pm.graph_min_timesteps:
            self.population_stats.append(np.nan*np.ones(self.eco_env.num_of_species))
        for spc in range(self.eco_env.num_of_species):
            self.population_stats[self.eco_env.t-1][spc]=eb.Organism.get_species_count(spc)

        self.canvas.delete("all")
        self.axs[0].clear()
        self.axs[1].clear()
        
        population_t=np.array(self.population_stats)
        population_t_now=population_t[self.eco_env.t-1]
        self.pstats_plots_pie = self.axs[0].pie(population_t_now,
                                            textprops={'fontsize': 6},
                                            labels=[f"{_[1]['name']} ({population_t_now[_[1]['species']]/np.sum(population_t_now):.2%})"
                                                     for _ in self.eco_env.eco_species_constructor],
                                            colors=self.colours)
        plt.gca().set_prop_cycle(color=self.colours)
        self.pstats_plots_plot = self.axs[1].plot(population_t,label=[_[1]['name'] for _ in self.eco_env.eco_species_constructor])

        self.axs[1].legend(loc='upper left',fontsize=4)
        self.graph.draw()


        for org in eb.Organism.get_organism_array():
            self.canvas.create_oval(org.poz[0] - (np.sqrt(org.size)*pm.organism_size_scale*org.env.env_size/2), 
                                    org.poz[1] - (np.sqrt(org.size)*pm.organism_size_scale*org.env.env_size/2),
                                    org.poz[0] + (np.sqrt(org.size)*pm.organism_size_scale*org.env.env_size/2), 
                                    org.poz[1] + (np.sqrt(org.size)*pm.organism_size_scale*org.env.env_size/2),
                                    fill=org.colour,
                                    outline=org.colour)

        self.master.after(pm.t_between_updates_ms, lambda: self.update(dt))

root = tk.Tk()

root.configure(width=eb.ecosys.env_size, 
               height=eb.ecosys.env_size,
               bg=pm.graph_bg_hex)

sim = Simulation(root, eco_env=eb.ecosys)




# model a system of organisms as a physical dynamical system according to a food chain. upon coming into proximity of organisms, they have different probabilities of successful predation, escape, and reproduction, and may compete over resources and also starve. show a view depicting organism 'movement'/distribution and one showing ecosystem composition over time.

