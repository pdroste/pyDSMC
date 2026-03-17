"""
Provides a class definition for a DSMC particle handler.
"""
import numpy as np

class DSMCParticleHandler():
    @staticmethod
    def propagate_particles(particles, timestep, dim):
        "Simple forward propagation of particle based on velocity."
        r = np.empty(shape=(dim, len(particles)))
        v = np.empty(shape=(dim, len(particles)))

        for i in range(len(particles)):
            r[:,i] = particles[i].r
            v[:,i] = particles[i].v

        r = r + timestep * v

        for i in range(len(particles)):
            particles[i].r = r[:,i]
            particles[i].v = v[:,i]