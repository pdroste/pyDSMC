"""
Provides a class definition for a velocity distribution.
"""
import numpy as np
from GenericDistribution import GenericDistribution 

class VelocityDistribution():

    def __init__(self, v_lim, v, N):
        self.distribution = GenericDistribution(v_lim, v, N)

    @property
    def v_lim(self):
        return self.distribution.x_lim
    
    @v_lim.setter
    def v_lim(self, new_v_lim: np.ndarray):
        self.distribution.x_lim = new_v_lim

    @property
    def v(self):
        return self.distribution.x
    
    @v.setter
    def v(self, new_v: np.ndarray):
        self.distribution.x = new_v

    @property
    def f(self):
        return self.distribution.f
    
    @f.setter
    def f(self, new_f: np.ndarray):
        self.distribution.f = new_f

    @property
    def f_max(self):
        return self.distribution.f_max
    
    @f_max.setter
    def f_max(self):
        """
        f_max should never be set externally, only by VelocityDistribution object.
        """
        pass

    @property
    def n(self):
        return self.distribution.n
    
    @n.setter
    def n(self):
        """
        The particle density should never be set externally, only by VelocityDistribution object.
        """
        pass
    
    def moment_of(self, property_distribution):
        return self.distribution.moment_of(property_distribution)