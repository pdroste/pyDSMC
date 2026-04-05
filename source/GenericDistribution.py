"""
Provides a class definition for a generic distribution.
"""
import numpy as np

class GenericDistribution():

    def __init__(self, x_lim, x, N):
        self.x_lim = x_lim
        self.x = x[np.argsort(x)]
        self.N = N[np.argsort(x)]

    @property
    def x_lim(self):
        return self.__x_lim
    
    @x_lim.setter
    def x_lim(self, new_x_lim: np.ndarray):
        if new_x_lim.size() != 2:
            raise ValueError(f"Distribution bounds for object {self} \
                             of type {type(self)} is not of size 2")
        if new_x_lim[1] <= new_x_lim[0]:
            new_x_lim = np.flip(new_x_lim)

        self.__x_lim = new_x_lim

    @property
    def x(self):
        return self.__x
    
    @x.setter
    def x(self, new_x: np.ndarray):
        if new_x.ndim != 2 or new_x.shape[0] != 3:
            raise ValueError(f"Distribution input for object {self} \
                             of type {type(self)} is not of shape (3,N).")
        else:
            self.__x = new_x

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
        return np.trapezoid(self.x, property_distribution*self.f)