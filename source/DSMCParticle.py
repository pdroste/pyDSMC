"""
Provides a class definition for a DSMC particle.
"""
import numpy as np

class DSMCParticle():
    rng = np.random.default_rng()

    def __init__(self, r_0, v_0, m, N_p):
        self.r = r_0
        self.v = v_0
        self.m = m
        self.N_p = N_p

    @property
    def r(self):
        return self.__r
    
    @r.setter
    def r(self, new_r):
        self.__r = new_r

    @property
    def v(self):
        """
        Absolute velocity in the inertial reference frame.
        """
        return self.__v
    
    @v.setter
    def v(self, new_v):
        self.__v = new_v

    @property
    def N_p(self):
        """
        Number of molecules that are represented by this particle.
        """
        return self.__N_p
    
    @N_p.setter
    def N_p(self, new_N_p):
        if new_N_p > 0:
            self.__N_p = new_N_p
        else:
            pass

    @property
    def m(self):
        """
        Mass of a single molecule of those contained in this particle.
        """
        return self.__m
    
    @m.setter
    def m(self, new_m):
        if new_m > 0:
            self.__m = new_m
        else:
            pass

    @property
    def momentum(self):
        """
        Lumped momentum of the molecules represented by this particle.
        """
        return self.m * self.v * self.N_p
    
    @property
    def energy(self):
        """
        Lumped kinetic energy of the molecules represented by this particle.
        """
        return 0.5 * self.m * np.sum(np.square(self.v)) * self.N_p