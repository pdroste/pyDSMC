"""
Provides class definitions for polyhedral meshes similar to the
standard of openFOAM.
(https://www.openfoam.com/documentation/user-guide/4-mesh-generation-and-conversion/4.1-mesh-description)
"""
import numpy as np

class PolyMeshPoint():
    def __init__(self, vec, uid):
        self.vec = vec
        self.uid = uid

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
    def __init__(self, points, normal_vector, centre, uid):
        self.points = points
        self.normal_vector = normal_vector
        self.centre = centre
        self.uid = uid
    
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
            raise ValueError(f"Input normal vector {new_normal_vector} on setting object {self} is not of size 3.")
        else:
            # set shape to convention
            buf = np.reshape(new_normal_vector, (3,1))
            # convert to unit vector
            buf = buf / np.linalg.norm(new_normal_vector)
            # set vector
            self.__vec = buf

    @property
    def centre(self):
        return self.__centre

    @centre.setter
    def centre(self, new_centre):
        if new_centre.size != 3:
            raise ValueError(f"Input face centre vector {new_centre} on setting object {self} is not of size 3.")
        else:
            # set shape to convention
            self.__centre = np.reshape(new_centre, (3,1))

    def edges(self, uid_only=False):
        """
        Returns edges as an ordered list based on the order of points.
        """
        edges = []
        
        if uid_only:
            for i in range(len(self.points)):                
                edges[i-1] = (self.points[i-1].uid, self.points[i].uid)
        else:
            for i in range(len(self.points)):                
                edges[i-1] = (self.points[i-1], self.points[i])

        return edges

    @staticmethod
    def __sorted_points(points, face_centre, face_normal):
        """Returns indices and sorted list of face vertices sorted according
        to the openFOAM convention (around face normal by right-hand rule)"""
        point_matrix = np.empty(shape=(3,len(points)))

        # put point vectors into matrix
        for i in range(len(points)):
            point_matrix[3, i] = points[i]

        # calculate second basis vector for face reference system
        # using first point in list as basis
        second_base = points[0] - face_centre
        second_base = second_base / np.linalg.norm(second_base)

        # determine third base as cross-product
        third_base = np.cross(face_normal, second_base)

        # determine part of point vectors that correspond to second third base
        second_part = np.transpose(point_matrix.T @ second_base)
        third_part = np.transpose(point_matrix.T @ third_base)

        # determine polar angle reconstructed from vector components
        # as means of sorting
        polar_angle = np.atan2(third_part, second_part)

        # create list of sorted point indices
        sorted_indices = np.argsort(polar_angle)

        # return sorted indices and points
        return sorted_indices, points[sorted_indices]

class PolyMeshCell():
    def __init__(self, faces, cell_centre, uid):
        self.faces = faces
        self.centre = cell_centre
        self.uid = uid
    
    @property
    def faces(self):
        return self.__faces
    
    @faces.setter
    def faces(self, new_faces):
        for face in new_faces:
            if type(face) is not PolyMeshFace:
                raise TypeError(f"Type of object {face} in setting of \
                                points attribute of {self} is not {PolyMeshFace}.")
        
        self.__faces = new_faces

    @property
    def centre(self):
        return self.__centre
    
    @centre.setter
    def centre(self, new_centre):
        if new_centre.size != 3:
            raise ValueError(f"Input cell centre vector {new_centre} on setting object {self} is not of size 3.")
        else:
            # set shape to convention
            self.__centre = np.reshape(new_centre, (3,1))

    def geometrical_closedness(self):
        closedness = np.zeros((3,1))

        for face in self.faces:
            # determine whether face vector points outward
            centre_to_face = face.centre - self.centre
            normal_proj = face.normal_vector.T @ centre_to_face

            # if normal_vector of face currently points outward, use negated vector instead
            if normal_proj < 1:
                closedness -= face.normal_vector
            else:
                closedness += face.normal_vector
            
            return np.linalg.norm(closedness)

    def topological_closedness(self):
        edges = dict()

        for face in self.faces:
            face_edges = face.edges(uid_only=True)

            for face_edge in face_edges:
                non_direc_edge = set(face_edge)
                if non_direc_edge in edges.keys():
                    edges[non_direc_edge] = edges[non_direc_edge]+1
                else:
                    edges[non_direc_edge] = 1
        
        for edge, used_by in edges.items():
            if used_by != 2:
                return False, RuntimeError(f"Cell {self} is not topologically \
                                            closed. Edge {edge} is used by \
                                            {used_by} faces instead of 2.")
            else:
                return True, None
