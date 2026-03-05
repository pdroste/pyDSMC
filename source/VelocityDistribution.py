"""
Provides a class definition for a velocity distribution.
"""
import numpy as np

class VelocityDistribution():

    def __init__(self, v_lim, v, N):
        self.v_lim = v_lim
        self.v = v[np.argsort(v)]
        self.N = N[np.argsort(v)]

    @property
    def v_lim(self):
        return self.__v_lim
    
    @v_lim.setter
    def v_lim(self, new_v_lim: np.ndarray):
        if new_v_lim.size() != 2:
            raise ValueError(f"Velocity bounds for object {self} \
                             of type {type(self)} is not of size 2")
        if new_v_lim[1] <= new_v_lim[0]:
            new_v_lim = np.flip(new_v_lim)

        self.__v_lim = new_v_lim

    @property
    def v(self):
        return self.__v
    
    @v.setter
    def v(self, new_v: np.ndarray):
        if new_v.ndim != 2 or new_v.shape[0] != 3:
            raise ValueError(f"Velocity distribution input for object {self} \
                             of type {type(self)} is not of shape (3,N).")
        else:
            self.__v = new_v

    @property
    def f(self):
        return self.__f
    
    @f.setter
    def f(self, new_f: np.ndarray):
        if new_f.ndim != 2 or new_f.shape[0] != 3:
            raise ValueError(f"Velocity distribution input for object {self} \
                             of type {type(self)} is not of shape (3,N).")
        else:
            self.__f = self._normalize_f(new_f)
        self.__f_max = np.max(self.f, axis=1)
        self.__n = self.moment_of(1)

    @property
    def f_max(self):
        return self.__f_max
    
    @f_max.setter
    def f_max(self):
        """
        f_max should never be set externally, only by VelocityDistribution object.
        """
        pass

    @property
    def n(self):
        return self.__n
    
    @n.setter
    def n(self):
        """
        The particle density should never be set externally, only by VelocityDistribution object.
        """
        pass

    @staticmethod
    def _normalize_f(f):
        return f/np.sum(f, axis=1, keepdims=True)
    
    def moment_of(self, property_distribution):
        return np.trapezoid(self.v, property_distribution*self.f)