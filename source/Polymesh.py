"""
Provides class definitions for polyhedral meshes similar to the
standard of openFOAM.
(https://www.openfoam.com/documentation/user-guide/4-mesh-generation-and-conversion/4.1-mesh-description)
"""
import numpy as np

class PolyMeshPoint():
    def __init__(self, vec):
        self.vec = vec

    def __iter__(self):
        yield from self.vec.tolist()

    @property
    def vec(self):
        return self.__vec
    
    @property
    def vec(self, new_vec):
        if new_vec.size != 3:
            raise ValueError(f"Input vector {new_vec} on setting \
                             object {self} is not of size 3.")
        else:
            self.__vec = np.reshape(new_vec, (1,3))

    