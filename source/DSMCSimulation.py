"""
Provides a class definition for a DSMC simulation.
"""
import numpy as np

class DSMCSimulation():
    def __init__(self, timestep):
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
