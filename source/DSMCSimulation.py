"""
Provides a class definition for a DSMC simulation.
"""
import numpy as np
from DSMCParticleHandler import DSMCParticleHandler

class DSMCSimulation():
    def __init__(self, timestep, particle_handler=None, rng=None):
        if particle_handler is None:
            self.particle_handler = DSMCParticleHandler()
        else:
            self.particle_handler = particle_handler

        if rng is None:
            self.rng = np.random.default_rng

        self.timestep = timestep
        self.particles  = None

    @property
    def particles(self):
        return self.__particles
    
    @particles.setter
    def particles(self, new_particles):
        self.__particles = new_particles

    @property
    def timestep(self):
        return self.__timestep
    
    @timestep.setter
    def timestep(self, new_timestep):
        if new_timestep > 0:
            self.__timestep = new_timestep
        else:
            pass
