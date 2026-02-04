This is a Population Dynamical System Simulator.

FEATURES
+ Has a p_ab matrix where p_ab is probability a is eaten/killed by b, allowing for complex food chains, and plants fit into this by extension of the generalisation

+ Ecosystem superclass controls the surrounding ecosystem params and controls the child (Organism) class.

+ Reproduction probabilities can vary, and reproduction allows offspring to move a bit from the site of their birth, to avoid rapid exponential growth/population explosions

+ Added pie chart and line graphs to show population labelled 

+ Zoom fuctionality

HOW TO RUN
Call `python -m Eco.run` from outside Eco package

PIP REQUIREMENTS
matplotlib==3.10.0,
numpy==2.0.2

PYTHON VERSION
python >= 3.11.4

WARNINGS
+ Exponential population growth causes simulator to run slowly due to large calculation volumes under certain conditions.

LICENSE
This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

