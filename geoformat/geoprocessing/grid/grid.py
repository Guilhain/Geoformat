from functools import cached_property

from geoformat.conf.variable_validator import VariableValidator
from geoformat.conversion.bbox_conversion import bbox_to_polygon_coordinates
from geoformat.index.geometry.grid import (
    point_to_g_id,
    g_id_to_bbox,
    g_id_to_point,
)
from geoformat.draw.draw import draw_geolayers
from geoformat.geoprocessing.geoparameters.bbox import point_bbox_position

def deduce_float_width_precision(float_value):
    if isinstance(float_value, int):
        float_value = float(float_value)
    if isinstance(float_value, float):
        value_split = str(float_value).split(".")
        if len(value_split) == 2:
            before_comma_value, after_comma_values = value_split
        else:
            before_comma_value = value_split[-1]
            after_comma_values = '0'

        if after_comma_values == '0':
            width_after_comma = 0
        else:
            width_after_comma = len(after_comma_values)

        if before_comma_value == '0':
            width_before_comma = 0
        else:
            width_before_comma = len(before_comma_value)

        return width_before_comma, width_after_comma


class Grid:

    def __init__(self, grid_bbox, x_mesh_size=None, y_mesh_size=None, x_nb_mesh=None, y_nb_mesh=None,  x_grid_origin=0., y_grid_origin=0., grid_precision=None):
        """

            grid_bbox: Is the reference bbox around which the grid will be built.
                This bbox must fits with the mesh pitch of the grid.
                The bbox will be recalculed by this class in several cases :
                    - if x_mesh_size or y_mesh_size does not fit with bbox
                    - if x_mesh_size or y_mesh_size are not compatible with x_grid_origin or y_grid_origin
                    - if x_nb_mesh_size or x_nb_mesh_size are not compatible with x_grid_origin or y_grid_origin
                    To avoid errors, we recommend placing x_grid_origin or y_grid_origin outside the grid_bbox or on one
                     of its 4 cardinal points.
        """

        self._check_grid_parameters(
            grid_bbox=grid_bbox,
            x_mesh_size=x_mesh_size,
            y_mesh_size=y_mesh_size,
            y_nb_mesh=y_nb_mesh,
            x_nb_mesh=x_nb_mesh,
            x_grid_origin=x_grid_origin,
            y_grid_origin=y_grid_origin,
            grid_precision=grid_precision,
        )

        self._grid_bbox = grid_bbox
        self._x_grid_origin = x_grid_origin
        self._y_grid_origin = y_grid_origin
        self._grid_precision = grid_precision

        self._grid_type = self._deduce_grid_type(
            x_mesh_size=x_mesh_size,
            y_mesh_size=y_mesh_size,
            x_nb_mesh=x_nb_mesh,
            y_nb_mesh=y_nb_mesh
        )

        self._x_mesh_size, self._y_mesh_size, self._x_nb_mesh, self._y_nb_mesh, self._grid_g_id_bbox = self._define_mesh_size_and_nb_mesh_and_grid_g_id_bbox(
            grid_type=self._grid_type,
            grid_bbox=self._grid_bbox,
            x_mesh_size=x_mesh_size,
            y_mesh_size=y_mesh_size,
            x_nb_mesh=x_nb_mesh,
            y_nb_mesh=y_nb_mesh,
            x_grid_origin=self.x_grid_origin,
            y_grid_origin=self.y_grid_origin,
            grid_precision=self.grid_precision
        )

        print('hiih', self._x_nb_mesh, self._y_nb_mesh, self.grid_g_id_bbox)

        self._geolayer = None

    def _check_grid_precision(self, grid_precision):
        VariableValidator.validate_int_value(var=grid_precision, var_name='grid_precision', allow_none_value=True)
        VariableValidator.validate_number_is_positive(var=grid_precision, var_name='grid_precision', allow_none_value=True)

    def _check_grid_mesh_parameters(self, x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh, x_grid_origin, y_grid_origin):

        # x_mesh_size // y_mesh_size
        VariableValidator.validate_float_or_int_value(var=x_mesh_size, var_name='x_mesh_size', allow_none_value=True)
        VariableValidator.validate_number_is_positive(var=x_mesh_size, var_name='x_mesh_size', allow_none_value=True)
        VariableValidator.validate_float_or_int_value(var=y_mesh_size, var_name='y_mesh_size', allow_none_value=True)
        VariableValidator.validate_number_is_positive(var=y_mesh_size, var_name='y_mesh_size', allow_none_value=True)

        # x_nb_mesh // y_nb_mesh
        VariableValidator.validate_int_value(var=x_nb_mesh, var_name='x_nb_mesh', allow_none_value=True)
        VariableValidator.validate_number_is_positive(var=x_nb_mesh, var_name='x_nb_mesh', allow_none_value=True)
        VariableValidator.validate_int_value(var=y_nb_mesh, var_name='y_nb_mesh', allow_none_value=True)
        VariableValidator.validate_number_is_positive(var=y_nb_mesh, var_name='y_nb_mesh', allow_none_value=True)

        # x_grid_origin // y_grid_origin
        VariableValidator.validate_float_or_int_value(var=x_grid_origin, var_name='x_grid_origin', allow_none_value=True)
        VariableValidator.validate_float_or_int_value(var=y_grid_origin, var_name='y_grid_origin', allow_none_value=True)


    def _check_grid_bbox(self, grid_bbox):

        VariableValidator.validate_bbox(var=grid_bbox, var_name='grid_bbox', allow_no_area_bbox=False)


    def _deduce_grid_type(self, x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh):

        # check grid type
        grid_type = None
        if x_mesh_size is not None:
            if y_mesh_size is not None:
                grid_type = "mesh size"
            else:
                assert x_mesh_size is not None and y_mesh_size is not None, 'when x_mesh_size is filled then y_mesh_size must be filled too'
        elif x_nb_mesh is not None:
            if y_nb_mesh is not None:
                grid_type = "nb mesh"
            else:
                assert x_nb_mesh is not None and x_nb_mesh is not None, 'when x_nb_mesh is filled then x_nb_mesh must be filled too'
        else:
            assert x_mesh_size is not None or y_mesh_size is not None or x_nb_mesh is not None or y_mesh_size is not None, \
                """You have to choose whether you want to make a grid by defining the size of each mesh or the number \
                 of mesh you want. 
                 If you want to define the grid according to the size of the meshes, you must fill x_mesh_size and \
                 y_mesh_size parameters. 
                 If you want to define the grid according to a number of meshes, you must fill the x_nb_mesh and \
                 y_nb_mesh parameters"""

        return grid_type


    def _check_grid_parameters(self, grid_bbox, x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh, x_grid_origin, y_grid_origin, grid_precision):

        # check grid bbox
        self._check_grid_bbox(grid_bbox=grid_bbox)

        # check mesh size
        self._check_grid_mesh_parameters(x_mesh_size=x_mesh_size, y_mesh_size=y_mesh_size, x_nb_mesh=x_nb_mesh, y_nb_mesh=y_nb_mesh, x_grid_origin=x_grid_origin, y_grid_origin=y_grid_origin)

        # check grid precision
        self._check_grid_precision(grid_precision=grid_precision)

    def __deduce_grid_width_height(self, grid_bbox):
        grid_width = grid_bbox[2] - grid_bbox[0]
        grid_height = grid_bbox[3] -  grid_bbox[1]

        return grid_width, grid_height


    def __compute_x_and_y_mesh_size_tmp(self, grid_type, x_grid_origin, y_grid_origin, grid_bbox, grid_width, grid_height, x_nb_mesh, y_nb_mesh, x_mesh_size, y_mesh_size):

        if grid_type == "nb mesh":
            if point_bbox_position(point=[x_grid_origin, y_grid_origin], bbox=grid_bbox)[0] in {'Exterior', 'Boundary'}:
                x_mesh_size_tmp = grid_width / x_nb_mesh  # here we define like x_grid_origin was from x_min bbox
                y_mesh_size_tmp = grid_height / y_nb_mesh # here we define like y_grid_origin was from y_min bbox
            else:
                x_mesh_size_tmp = max([x_grid_origin - grid_bbox[0], grid_bbox[2] - x_grid_origin])
                y_mesh_size_tmp = max([y_grid_origin - grid_bbox[1], grid_bbox[3] - y_grid_origin])
        else: # grid_type == "mesh size"
            x_mesh_size_tmp = x_mesh_size
            y_mesh_size_tmp = y_mesh_size

        return x_mesh_size_tmp, y_mesh_size_tmp


    def __compute_g_id_bbox(self, x_min_y_min, x_max_y_max, x_mesh_size, y_mesh_size, x_grid_origin, y_grid_origin, grid_precision):
        """
            This function returns the grid bbox expressed in its own reference frame (g_id)
        """

        # compute g_id bbox [do not use x_min_y_min_g_id_generator because they are built with x_mesh_size_tmp
        # and y_mesh_size_tmp]
        x_min_y_min_g_id = list(point_to_g_id(
            point=x_min_y_min,
            mesh_size_x=x_mesh_size,
            mesh_size_y=y_mesh_size,
            x_grid_origin=x_grid_origin,
            y_grid_origin=y_grid_origin,
            grid_precision=grid_precision
        ))
        x_max_y_max_g_id = list(point_to_g_id(
            point=x_max_y_max,
            mesh_size_x=x_mesh_size,
            mesh_size_y=y_mesh_size,
            x_grid_origin=x_grid_origin,
            y_grid_origin=y_grid_origin,
            grid_precision=grid_precision
        ))
        print(x_min_y_min_g_id)
        print(x_max_y_max_g_id)
        g_id_bbox = x_min_y_min_g_id[-1] + x_max_y_max_g_id[0]

        return g_id_bbox


    def _define_mesh_size_and_nb_mesh_and_grid_g_id_bbox(self, grid_type, grid_bbox, x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh, x_grid_origin, y_grid_origin, grid_precision):
        """
        At this step we will define :
            x_mesh_size,
            y_mesh_size,
            x_nb_mesh,
            y_nb_mesh,
            grid_g_id_bbox

        """
        # Deduce x_mesh_size_tmp and y_mesh_size tmp
        grid_width, grid_height = self.__deduce_grid_width_height(grid_bbox=grid_bbox)
        print("grid_width", grid_width)
        print("grid_height",grid_height)

        # Compute first iteration of mesh_size.
        # When grid_type is "nb mesh" x and y mesh_size are temporary, because we have to adjust them
        x_mesh_size_tmp, y_mesh_size_tmp = self.__compute_x_and_y_mesh_size_tmp(
            grid_type,
            x_grid_origin,
            y_grid_origin,
            grid_bbox,
            grid_width,
            grid_height,
            x_nb_mesh,
            y_nb_mesh,
            x_mesh_size,
            y_mesh_size
        )

        # Now resize grid_width and grid_height to be aligned with x_grid_origin and y_grid_origin
        x_min_y_min = [grid_bbox[0], grid_bbox[1]]
        x_max_y_max = [grid_bbox[2], grid_bbox[3]]

        x_min_y_min_g_id_generator = list(point_to_g_id(point=x_min_y_min, mesh_size_x=x_mesh_size_tmp, mesh_size_y=y_mesh_size_tmp, x_grid_origin=x_grid_origin, y_grid_origin=y_grid_origin, grid_precision=grid_precision))
        # if there is more than 1 g_id then x_min_y_min is at tile intersection, then we don't have to adapt x_mesh_size and y_mesh_size
        # point x_min y_min
        grid_x_min_y_min = g_id_to_point(g_id=x_min_y_min_g_id_generator[-1], mesh_size_x=x_mesh_size_tmp, mesh_size_y=y_mesh_size_tmp, position='SW', x_grid_origin=x_grid_origin, y_grid_origin=y_grid_origin)
        grid_width += grid_bbox[0] - grid_x_min_y_min[0]
        grid_height += grid_bbox[1] - grid_x_min_y_min[1]

        # point x_max y_max
        x_max_y_max_g_id_generator = list(point_to_g_id(
            point=x_max_y_max,
            mesh_size_x=x_mesh_size_tmp,
            mesh_size_y=y_mesh_size_tmp,
            x_grid_origin=x_grid_origin,
            y_grid_origin=y_grid_origin,
            grid_precision=grid_precision
        ))
        grid_x_max_y_max = g_id_to_point(g_id=x_max_y_max_g_id_generator[0], mesh_size_x=x_mesh_size_tmp, mesh_size_y=y_mesh_size_tmp, position='NE', x_grid_origin=x_grid_origin, y_grid_origin=y_grid_origin)
        grid_width += grid_x_max_y_max[0] - grid_bbox[2]
        grid_height += grid_x_max_y_max[1] - grid_bbox[3]

        print("grid_width", grid_width)
        print("grid_height",grid_height)


        if grid_type == "nb mesh":
            # in this case mesh size are square then we choose max value
            max_mesh_size = max([grid_width, grid_height])
            x_mesh_size = max_mesh_size / x_nb_mesh
            y_mesh_size = max_mesh_size / y_nb_mesh
        elif grid_type == "mesh size":
            x_nb_mesh = int(grid_width / x_mesh_size)
            y_nb_mesh = int(grid_height / y_mesh_size)

        # round x_mesh_size and y_mesh_size if necessary
        if grid_precision is not None:
            x_mesh_size = round(x_mesh_size, grid_precision)
            y_mesh_size = round(x_mesh_size, grid_precision)

        print('x_min_y_min', x_min_y_min)
        print('x_max_y_max', x_max_y_max)

        g_id_bbox = self.__compute_g_id_bbox(
            x_min_y_min,
            x_max_y_max,
            x_mesh_size,
            y_mesh_size,
            x_grid_origin,
            y_grid_origin,
            grid_precision
        )

        print('g_id_bbox', g_id_bbox)

        return x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh, g_id_bbox


    def g_id_to_bbox(self, g_id):

        return g_id_to_bbox(
            g_id=g_id,
            mesh_size_x=self.x_mesh_size,
            mesh_size_y=self.y_mesh_size,
            x_grid_origin=self.x_grid_origin,
            y_grid_origin=self.y_grid_origin,
            grid_precision=self.grid_precision
        )

    def vertex_to_g_id(self, vertex):

        return point_to_g_id(point=vertex, mesh_size_x=self.x_mesh_size, mesh_size_y=self.y_mesh_size)

    def g_id_geometry(self, g_id):

        g_id_coordinates = bbox_to_polygon_coordinates(bbox=self.g_id_to_bbox(g_id=g_id))
        return {"type": "Polygon", "coordinates": g_id_coordinates}

    def g_id_attributes(self, g_id):

        return {"g_id":  list(g_id), "g_id_x": g_id[0], "g_id_y": g_id[1], "bbox": self.g_id_to_bbox(g_id=g_id)}

    def g_id_to_feature(self, g_id):

        return {"attributes": self.g_id_attributes(g_id=g_id) , "geometry": self.g_id_geometry(g_id=g_id)}

    @cached_property
    def geolayer(self, name="grid"):

        bbox_width_precision = [deduce_float_width_precision(float_value=bbox_value) for bbox_value in self._grid_bbox]
        bbox_width = max([bbox_width_value[0]  for bbox_width_value in bbox_width_precision])
        bbox_precision = max([bbox_width_value[1]  for bbox_width_value in bbox_width_precision])
        self._geolayer = {
            "metadata": {
                "name": name,
                "fields": {
                    "g_id": {"type": "IntegerList", "index": 0},
                    "g_id_x": {"type": "Integer", "index": 1},
                    "g_id_y": {"type": "Integer", "index": 2},
                    "bbox": {"type": "RealList", "width": bbox_width, "precision": bbox_precision, "index": 3}
                },
                "geometry_ref": {
                    "type": {"Polygon"}
                }
            },
            "features": {}
        }
        for i_feat, g_id in enumerate(self.grid_g_id()):
            feature = self.g_id_to_feature(g_id=g_id)
            self._geolayer["features"][i_feat] = feature

        return self._geolayer

    @property
    def metadata(self):

        return {
            "grid_bbox": ...,
            "grid_g_id_bbox": self.grid_g_id_bbox,
            "x_mesh_size": self.x_mesh_size,
            "y_mesh_size": self.y_mesh_size,
            "x_origin": self.x_grid_origin,
            "y_origin": self.y_grid_origin,
            "x_nb_mesh": self.x_nb_mesh,
            "y_nb_mesh": self.y_nb_mesh,
            "grid_precision": self.grid_precision
        }

    @property
    def x_mesh_size(self):
        return self._x_mesh_size


    @property
    def y_mesh_size(self):
        return self._y_mesh_size

    @property
    def grid_bbox(self):

        ...

    @property
    def grid_g_id_bbox(self):

        return self._grid_g_id_bbox

    @property
    def x_grid_origin(self):

        return self._x_grid_origin

    @property
    def y_grid_origin(self):

        return  self._y_grid_origin

    @property
    def x_width(self):

        return self._x_width

    @property
    def y_width(self):

        return self._y_width

    @property
    def x_nb_mesh(self):

        return self._x_nb_mesh

    @property
    def y_nb_mesh(self):

        return self._y_nb_mesh


    @property
    def grid_precision(self):

        return self._grid_precision

    def grid_g_id(self):
        g_id_x_min, g_id_y_min, g_id_x_max, g_id_y_max = self.grid_g_id_bbox
        print("self.grid_g_id_bbox", self.grid_g_id_bbox)
        for g_id_x in range(g_id_x_min, g_id_x_max+1):
            for g_id_y in range(g_id_y_min, g_id_y_max+1):
                yield (g_id_x, g_id_y)


    def draw(self, graticule=False, include_grid_bbox=False):
        if include_grid_bbox is True:
            grid_bbox_geolayer = {
                "metadata": {"name": "grid_bbox", "geometry_type": {"type": {"Polygon"}}},
                "features": {
                    0: {
                        "geometry": {
                            "type": "Polygon",
                            "coordinates": bbox_to_polygon_coordinates(bbox=self._grid_bbox)
                        }
                    }
                }
            }
        else:
            grid_bbox_geolayer = {
                "metadata": {"name": "grid_bbox"},
                "features": {}
            }

        return draw_geolayers(geolayer_list=[self.geolayer, grid_bbox_geolayer], graticule=graticule)


def ceate_grid_with_mesh_size():

    ...

def create_grid_with_nb_mesh():

    ...

if __name__ == "__main__":
    # g = Grid(**{
    #     "grid_bbox": (0, 0, 10, 10),
    #     "x_nb_mesh": 3,
    #     "y_nb_mesh": 3,
    #     "x_grid_origin": 0,
    #     "y_grid_origin": 0,
    #     "grid_precision": 2
    # }
    #          )
    # print(g.x_nb_mesh, g.y_nb_mesh)
    # g.draw(graticule=True, include_grid_bbox=True)



    # # NOT good on x_nb_mesh, y_nb_mesh
    # g = Grid(
    #     **{
    #         "grid_bbox": (-10, -10, 10, 10),
    #         "x_nb_mesh": 3,
    #         "y_nb_mesh": 3,
    #         "x_grid_origin": 0,
    #         "y_grid_origin": 0,
    #         "grid_precision": 2
    #     }
    # )
    # print(g.grid_g_id_bbox)
    # print(g.x_nb_mesh, g.y_nb_mesh)
    # print(g.x_mesh_size, g.y_mesh_size)
    # g.draw(graticule=True, include_grid_bbox=True)




    # NOT good 2 on x_nb_mesh, y_nb_mesh
    g = Grid(
        **{
            "grid_bbox": (-10, -10, 10, 10),
            "x_mesh_size": 6.67,
            "y_mesh_size": 6.67,
            "x_grid_origin": 0,
            "y_grid_origin": 0,
            "grid_precision": 2
        }
    )
    print(g.grid_g_id_bbox)
    print(g.x_nb_mesh, g.y_nb_mesh)
    print(g.x_mesh_size, g.y_mesh_size)
    g.draw(graticule=True, include_grid_bbox=True)






    # for p in point_to_g_id([0, 0], 0.0, 0.0, 0.0, 0.0, None):
    #     print(p)
    # g = Grid(**                {
    #                 "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
    #                 "x_mesh_size": 1,
    #                 "y_mesh_size": 1
    #             },)

#     g._check_grid_parameters(**dict(grid_bbox = (-10.5, -10.5, 10.5, 10.5), x_mesh_size = 1, y_mesh_size = 1,
# x_nb_mesh = None, y_nb_mesh = None, x_grid_origin = None, y_grid_origin = None,
# grid_precision = None))


    # g = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_mesh_size=1, y_mesh_size=1)
    # g._x_mesh_size, g._y_mesh_size, g._x_nb_mesh, g._y_nb_mesh, g._grid_g_id_bbox
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g.geolayer))
    # # g.draw()
    # print(
    #     f"""
    #     g_result = {{
    #         "self._x_mesh_size": {g._x_mesh_size},
    #         "self._y_mesh_size": {g._y_mesh_size},
    #         "self._x_nb_mesh": {g._x_nb_mesh},
    #         "self._y_nb_mesh": {g._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    #
    #
    # g2 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_mesh_size=1, y_mesh_size=1, x_grid_origin=-10.5, y_grid_origin=-10.5)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g2.geolayer))
    # print(g2.geolayer['metadata']["name"])
    # # g2.draw()
    # print(
    #     f"""
    #     g2_result = {{
    #         "self._x_mesh_size": {g2._x_mesh_size},
    #         "self._y_mesh_size": {g2._y_mesh_size},
    #         "self._x_nb_mesh": {g2._x_nb_mesh},
    #         "self._y_nb_mesh": {g2._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g2._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    #
    # g3 = Grid(grid_bbox=(-10, -10, 10, 10), x_nb_mesh=2, y_nb_mesh=2)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g3.geolayer))
    # print(g3.metadata)
    # g3.draw(include_grid_bbox=False, graticule=True)
    # print(
    #     f"""
    #     g3_result = {{
    #         "self._x_mesh_size": {g3._x_mesh_size},
    #         "self._y_mesh_size": {g3._y_mesh_size},
    #         "self._x_nb_mesh": {g3._x_nb_mesh},
    #         "self._y_nb_mesh": {g3._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g3._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    #
    #
    # g4 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=-1, y_grid_origin=1)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g4.geolayer))
    # print(g4.metadata)
    # g4.draw(include_grid_bbox=True, graticule=True)
    # print(
    #     f"""
    #     g4_result = {{
    #         "self._x_mesh_size": {g4._x_mesh_size},
    #         "self._y_mesh_size": {g4._y_mesh_size},
    #         "self._x_nb_mesh": {g4._x_nb_mesh},
    #         "self._y_nb_mesh": {g4._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g4._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    #
    #
    # g5 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=-9, y_grid_origin=-9)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g5.geolayer))
    # print(g5.metadata)
    # g5.draw(include_grid_bbox=True, graticule=True)
    # print(
    #     f"""
    #     g5_result = {{
    #         "self._x_mesh_size": {g5._x_mesh_size},
    #         "self._y_mesh_size": {g5._y_mesh_size},
    #         "self._x_nb_mesh": {g5._x_nb_mesh},
    #         "self._y_nb_mesh": {g5._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g5._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    #
    # g6 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=9, y_grid_origin=9)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g6.geolayer))
    # print(g6.metadata)
    # g6.draw(include_grid_bbox=True, graticule=True)
    # print(
    #     f"""
    #     g6_result = {{
    #         "self._x_mesh_size": {g6._x_mesh_size},
    #         "self._y_mesh_size": {g6._y_mesh_size},
    #         "self._x_nb_mesh": {g6._x_nb_mesh},
    #         "self._y_nb_mesh": {g6._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g6._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    #
    # g7 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=-9, y_grid_origin=9)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g7.geolayer))
    # print(g7.metadata)
    # g7.draw(include_grid_bbox=True, graticule=True)
    # print(
    #     f"""
    #     g7_result = {{
    #         "self._x_mesh_size": {g7._x_mesh_size},
    #         "self._y_mesh_size": {g7._y_mesh_size},
    #         "self._x_nb_mesh": {g7._x_nb_mesh},
    #         "self._y_nb_mesh": {g7._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g7._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    # g8 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=9, y_grid_origin=-9)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g8.geolayer))
    # print(g8.metadata)
    # # g8.draw(include_grid_bbox=True, graticule=True)
    # print(
    #     f"""
    #     g8_result = {{
    #         "self._x_mesh_size": {g8._x_mesh_size},
    #         "self._y_mesh_size": {g8._y_mesh_size},
    #         "self._x_nb_mesh": {g8._x_nb_mesh},
    #         "self._y_nb_mesh": {g8._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g8._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    #
    # g9 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=-10.5, y_grid_origin=-10.5)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g9.geolayer))
    # print(g9.metadata)
    # g9.draw(include_grid_bbox=False, graticule=True)
    # print(
    #     f"""
    #     g9_result = {{
    #         "self._x_mesh_size": {g9._x_mesh_size},
    #         "self._y_mesh_size": {g9._y_mesh_size},
    #         "self._x_nb_mesh": {g9._x_nb_mesh},
    #         "self._y_nb_mesh": {g9._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g9._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )
    #
    # g10 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=0.5, y_grid_origin=0.5)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g10.geolayer))
    # print(g10.metadata)
    # g10.draw(include_grid_bbox=True, graticule=True)
    # print(
    #     f"""
    #     g10_result = {{
    #         "self._x_mesh_size": {g10._x_mesh_size},
    #         "self._y_mesh_size": {g10._y_mesh_size},
    #         "self._x_nb_mesh": {g10._x_nb_mesh},
    #         "self._y_nb_mesh": {g10._y_nb_mesh},
    #         "self._grid_g_id_bbox": {g10._grid_g_id_bbox},
    #     }}
    #
    #     """
    # )

    # print('oui', list(point_to_g_id(point=[-10.50, -10.5], mesh_size_x=10.5, mesh_size_y=10.5, x_grid_origin=-1, y_grid_origin=1)))

    # TODO add grid precision value on mesh size and co (if necessary)
    # TODO si grid precsion renseigné le prendre en compte sinon on s'en fou.  |     # TODO faire un point sur la notion de precision : grid_precision c'est l'output qui compte les input ne doivent pas
    # TODO faire les meme tests que pour les parametres x_nb_mesh et y_nb_mesh mais pour les parametres mesh_size
    # TODO mettre à jour la variable grid_bbox (attention self._grid_bbox est utilisé dans draw(), geolayer() et en input de _define_mesh_size_and_nb_mesh_and_grid_g_id_bbox
    # TODO [WIP] pour chaque méthode ecrire les cas de test et faire les test avec pytest
    # TODO unifier mesh_size_x, mesh_size_y ou x_mesh_size, y_mesh_size on penchera plutot pour mesh_size_x, mesh_size_y Du général au
