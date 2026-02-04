from . import params as pm
import numpy as np

# ecosystem superclass allows modular control/separation between ecosystem properties and organisms in it


class Ecosystem:
    numbered_organisms = {}
    organisms = {}
    alive_organisms = {}
    ctr = 0

    def __init__(self, eco_species_constructor, step_of_env_size, step_proximity, reproduce_steps, env_size):
        self.t = 0
        self.food_chain_matrix = np.array(
            [s['food_chain'] for n, s in eco_species_constructor])
        self.eco_species_constructor = eco_species_constructor
        self.env_size = env_size
        self.num_of_species = len(eco_species_constructor)
        self.reproduce_steps = reproduce_steps
        self.step_size = self.env_size/step_of_env_size
        self.proximity = step_proximity*self.step_size

    # fill system with creatures
    def ecosystem_from_constructor(self):
        for number, stats in self.eco_species_constructor:
            pos0 = (self.env_size/2) * \
                np.random.uniform(low=-1, high=1, size=(number, 2))
            for _ in pos0:
                Organism(pos=_, species_dict=stats, env=self)

        Ecosystem.numbered_organisms = Organism.numbered_organisms
        Ecosystem.organisms = Organism.organisms
        Ecosystem.alive_organisms = Organism.alive_organisms

# organism class to handle creatures


class Organism(Ecosystem):
    def __init__(self, pos, species_dict, env):
        self.env = env
        self.num = None
        self.pos = pos
        self.species_dict = species_dict
        self.species = species_dict['species']
        self.size = species_dict['size']
        self.colour = species_dict['colour']
        self.litter_size = species_dict['litter_size']
        self.reproductive_propensity = species_dict['reproductive_propensity']
        self.metabolism = species_dict['metabolism']
        self.starve_level = species_dict['starve_level']
        self.plant = species_dict['plant']
        self.name = species_dict['name']
        self.sex = None if self.plant else bool(np.random.randint(0, 2))

        self.food = 1.
        self.alive = True

        self.add_organism(self)

    def die(self):
        self.alive = False
        del self.__class__.numbered_organisms[self.num]

    def move(self, reprod=False):
        new_step = np.random.uniform(
            low=-self.env.step_size, high=self.env.step_size, size=2)
        if reprod:
            new_step *= self.env.reproduce_steps
            new_pos = self.pos + new_step

            if np.abs(new_pos[0]) > self.env.env_size/2:
                self.pos[0] = self.pos[0] - new_step[0]
            else:
                self.pos[0] = new_pos[0]

            if np.abs(new_pos[1]) > self.env.env_size/2:
                self.pos[1] = self.pos[1] - new_step[1]
            else:
                self.pos[1] = new_pos[1]

        elif not self.plant:
            new_pos = self.pos + new_step
            if np.abs(new_pos[0]) > self.env.env_size/2:
                self.pos[0] = self.pos[0] - new_step[0]
            else:
                self.pos[0] = new_pos[0]

            if np.abs(new_pos[1]) > self.env.env_size/2:
                self.pos[1] = self.pos[1] - new_step[1]
            else:
                self.pos[1] = new_pos[1]

    # logic to control starvation

    def hunger(self):
        if not self.plant:
            self.food -= self.metabolism
            if self.food <= self.starve_level:
                self.die()

    # logic governing if a meets b who will eat/kill who and with what probabilities
    def try_kill_eat(self, organism_b):
        attack_var, defend_var = np.random.uniform(size=2)

        attack = attack_var <= self.env.food_chain_matrix[organism_b.species, self.species]
        defend = defend_var <= self.env.food_chain_matrix[self.species,
                                                          organism_b.species]
        if attack and not defend:
            organism_b.die()
            self.food += organism_b.food*organism_b.size/self.size
            self.food = max(self.food, 1)
            return self

        elif not attack and defend:
            self.die()
            organism_b.food += self.food*self.size/organism_b.size
            organism_b.food = max(organism_b.food, 1)
            return organism_b

        else:
            return None

    # shifts and zooms positions to display positive positions for easier display compatibility
    @property
    def poz(self):
        return (pm.ZOOM*self.pos) + self.env.env_size/2

    # keep track of living organisms
    @classmethod
    def add_organism(cls, organism):
        organism.num = cls.ctr
        cls.numbered_organisms[organism.num] = organism
        cls.ctr += 1

    # logic governing reproduction disperses offspring for simulation stability - to avoid population explosion
    @classmethod
    def reproduce(cls, parent_a, parent_b=None):
        reproduce_interaction = np.random.uniform(size=1)
        if reproduce_interaction <= parent_a.reproductive_propensity:
            if parent_a.plant == (parent_b is None):
                if parent_a.plant:
                    for _ in range(parent_a.litter_size):
                        Organism(pos=parent_a.pos,
                                 species_dict=parent_a.species_dict,
                                 env=parent_a.env).move(reprod=True)
                else:
                    for _ in range(parent_a.litter_size):
                        Organism(pos=np.mean([parent_a.pos, parent_b.pos], axis=0),
                                 species_dict=parent_a.species_dict,
                                 env=parent_a.env).move(reprod=True)

    @classmethod
    def get_organism_array(cls):
        return np.array([*cls.numbered_organisms.values()])

    @classmethod
    def get_species_count(cls, species):
        return len([_ for _ in cls.get_organism_array() if _.species == species])

    @classmethod
    def update(cls, eco_env):
        org = cls.get_organism_array()
        for org in org:
            org.move()
            org.hunger()

        org = cls.get_organism_array()
        for org1 in org:
            for org2 in org:
                if org1.num < org2.num:
                    if np.linalg.norm(org1.pos-org2.pos) < eco_env.proximity and (not (org1.plant and org2.plant)) and org1.alive and org2.alive:
                        victor = org1.try_kill_eat(org2)
                        if (victor is None) and (org1.species == org2.species) and (not (org1.plant or org2.plant)):
                            cls.reproduce(org1, org2)

            if org1.plant and org1.alive:
                cls.reproduce(org1, None)

        eco_env.t += 1


ecosys = Ecosystem(**pm.ecosys_constructor)
ecosys.ecosystem_from_constructor()


# model a system of organisms as a physical dynamical system according to a food chain. upon coming into proximity of organisms, they have different probabilities of successful predation, escape, and reproduction, and may compete over resources and also starve. show a view depicting organism 'movement'/distribution and one showing ecosystem composition over time.
