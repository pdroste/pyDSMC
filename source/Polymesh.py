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
    
    @vec.setter
    def vec(self, new_vec):
        if new_vec.size != 3:
            raise ValueError(f"Input vector {new_vec} on setting \
                             object {self} is not of size 3.")
        else:
            self.__vec = np.reshape(new_vec, (3,1))

class PolyMeshFace():
    def __init__(self, points, normal_vector, face_centre):
        self.points = points
        self.normal_vector = normal_vector
        self.face_centre = face_centre
    
    @property
    def points(self):
        return self.__points
    
    @points.setter
    def points(self, new_points):
        for point in new_points:
            if type(point) is not PolyMeshPoint:
                raise TypeError(f"Type of object {point} in setting of \
                                points attribute of {self} is not {PolyMeshPoint}.")
        
        self.__points = new_points

    @property
    def normal_vector(self):
        return self.__normal_vector
    
    @normal_vector.setter
    def normal_vector(self, new_normal_vector):
        if new_normal_vector.size != 3:
            raise ValueError(f"Input normal vector {new_normal_vector} on setting \
                             object {self} is not of size 3.")
        else:
            # set shape to convention
            buf = np.reshape(new_normal_vector, (3,1))
            # convert to unit vector
            buf = buf / np.linalg.norm(new_normal_vector)
            # set vector
            self.__vec = buf

    @property
    def face_centre(self):
        return self.__face_centre

    @face_centre.setter
    def face_centre(self, new_face_centre):
        if new_face_centre.size != 3:
            raise ValueError(f"Input face centre vector {new_face_centre} on setting \
                             object {self} is not of size 3.")
        else:
            # set shape to convention
            self.__face_centre = np.reshape(new_face_centre, (3,1))
