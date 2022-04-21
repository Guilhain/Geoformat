from collections.abc import Sequence
from geoformat.obj.geometries.geometry import Vertex

from typing import List, Tuple, Dict, Union


class CoordinatesComposite:

    # @property
    # def parent(self) -> Component:
    #     return self._parent
    #
    # @parent.setter
    # def parent(self, parent: Component):
    #     """
    #     Optionally, the base Component can declare an interface for setting and
    #     accessing a parent of the component in a tree structure. It can also
    #     provide some default implementation for these methods.
    #     """
    #
    #     self._parent = parent

    def nb_vertex(self) -> int:
        return 1



class Coordinates(CoordinatesComposite, Sequence):

    def __init__(self, precision: float = None, tolerance: float = None):

        self._coordinates: List[Union[Coordinates, Vertex]] = []

        self.precision = precision
        self.tolerance = tolerance

    @property
    def coordinates(self):
        return self._coordinates

    def nb_vertex(self) -> int:

        return sum(coord.nb_vertex for coord in self.coordinates)

    def add_coordinates(self, coordinates: 'Coordinates'):

        if isinstance(coordinates, Coordinates):
            self._coordinates.append(coordinates)
        else:
            raise Exception

    def add_vertex(self, vertex: Vertex):
        if isinstance(vertex, Vertex):
            self._coordinates.append(vertex)
        else:
            raise  Exception

    # def insert_values(self, coordinates):
    #
    #     for value in coordinates:
    #         if isinstance(coordinates, Coordinates):
    #             self._coordinates.append(value)
    #         elif isinstance(value, (list, tuple)):
    #             self._coordinates.append(Coordinates(coordinates))
    #         elif isinstance(value, Vertex):
    #             pass

    def append(self, value) -> None:

        self._coordinates.append(value)

    def __getitem__(self, index):
        return self._coordinates[index]

    def __setitem__(self, key, value):
        if value != self._coordinates[key]:
            self._coordinates[key] = value

    def __delitem__(self, key):
        del self._coordinates[key]

    def __len__(self):
        return len(self._coordinates)

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        return str(self._coordinates)

    def nb_coord(self):
        pass

    def nb_part(self):
        pass


# def coordinates_list_to_coordinates_object(coordinates_list: Union[List, Tuple]) -> Coordinates:
#     def get_vertex(coordinates_list):
#         return Vertex(*coordinates_list)
#
#     # point
#     if isinstance(coordinates_list[0], (int, float)) and len(coordinates_list) == 2:
#         output_coordinates = Coordinates(coordinates=[get_vertex(coordinates_list)])
#     elif isinstance(coordinates_list[0], (list, tuple)):
#         output_coordinates = Coordinates()
#         for coordinates in enumerate(coordinates_list):
#             output_coordinates.insert_values(coordinates_list_to_coordinates_object(coordinates_list=coordinates))


def coordinates_list_to_coordinates_object(coordinates_list: Union[List, Tuple]) -> Coordinates:

    coordinates = Coordinates()
    if isinstance(coordinates_list[0], (int, float)) and len(coordinates_list) == 2:
        vertex = Vertex(*coordinates_list)
        coordinates.add_vertex(vertex)
    elif isinstance(coordinates_list[0], (list, tuple)):
        for coordinates_part in coordinates_list:
            coordinates.add_coordinates(coordinates_list_to_coordinates_object(coordinates_list=coordinates_part))
    else:
        raise Exception

    return coordinates

if __name__ == '__main__':
    # bio https://hackernoon.com/making-list-like-objects-in-python-the-right-way-6b1s3ws5
    l = [(1, -1), (2, -2), (3, -3), (4, -4)]
    print(l, type(l))
    coord = Coordinates()
    for l_v in l:
        coord.add_vertex(Vertex(*l_v))
    print(coord)


    # coordinates
    point_coordinates = [-115.81, 37.24]
    linestring_coordinates = [[8.919, 44.4074], [8.923, 44.4075]]
    polygon_coordinates = [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                           [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]
    multipoint_coordinates = [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]
    multilinestring_coordinates = [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]
    multipolygon_coordinates = [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
                                [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]

    point_geoformat_Coordinates = coordinates_list_to_coordinates_object(point_coordinates)
    linestring_geoformat_Coordinates = coordinates_list_to_coordinates_object(linestring_coordinates)
    print(linestring_geoformat_Coordinates)