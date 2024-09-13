import geoformat
from geoformat.conversion.bbox_conversion import bbox_to_polygon_coordinates
from geoformat.index.geometry.grid import (
    point_to_g_id,
    g_id_to_bbox,
    g_id_to_point,
)
from geoformat.draw.draw import draw_geolayers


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


        self._grid_bbox = grid_bbox
        self._x_grid_origin = x_grid_origin
        self._y_grid_origin = y_grid_origin

        self._grid_type, self._grid_precision = self._check_grid_parameters(
            grid_bbox=self._grid_bbox,
            x_mesh_size=x_mesh_size,
            y_mesh_size=y_mesh_size,
            y_nb_mesh=y_nb_mesh,
            x_nb_mesh=x_nb_mesh,
            x_grid_origin=self.x_grid_origin,
            y_grid_origin=self.y_grid_origin,
            grid_precision=grid_precision,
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

        print(self.x_nb_mesh, self.y_nb_mesh)
        self._geolayer = None

    def _check_grid_parameters(self, grid_bbox, x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh, x_grid_origin, y_grid_origin, grid_precision):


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

        # check grid precision
        if grid_precision is None:
            # deduce precision from bbox value and mesh_size
            print(grid_bbox)
            print(list(grid_bbox))
            print(float(x_mesh_size or x_nb_mesh))
            print(float(y_mesh_size or x_nb_mesh))
            print(float(x_grid_origin))
            print(float(y_grid_origin))
            grid_precision = max([deduce_float_width_precision(value)[1] for value in (list(grid_bbox) + [float(x_mesh_size or x_nb_mesh), float(y_mesh_size or x_nb_mesh), float(x_grid_origin), float(y_grid_origin)])])
        assert isinstance(grid_precision, int), "grid_precision must be integer"
        assert grid_precision >= 0, "grid_precision cannot be negative"

        return grid_type, grid_precision

    def _define_mesh_size_and_nb_mesh_and_grid_g_id_bbox(self, grid_type, grid_bbox, x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh, x_grid_origin, y_grid_origin, grid_precision):
        # check origin
        print("INPUT", "grid_type, grid_bbox, x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh, x_grid_origin, y_grid_origin, grid_precision", grid_type, grid_bbox, x_mesh_size, y_mesh_size, x_nb_mesh, y_nb_mesh, x_grid_origin, y_grid_origin, grid_precision)
        assert isinstance(x_grid_origin, (float, int))
        assert isinstance(y_grid_origin, (float, int))
        assert grid_type in {"nb mesh", "mesh size"}

        grid_width = grid_bbox[2] - grid_bbox[0]
        grid_height = grid_bbox[3] -  grid_bbox[1]
        print("first", grid_width, grid_height)
        if grid_type == "nb mesh":
            x_mesh_size_tmp = grid_width / x_nb_mesh  # here we define like x_grid_origin was from x_min bbox
            y_mesh_size_tmp = grid_height / y_nb_mesh # here we define like y_grid_origin was from y_min bbox
        elif grid_type == "mesh size":
            x_mesh_size_tmp = x_mesh_size
            y_mesh_size_tmp = y_mesh_size
        print("x_mesh_size_tmp", x_mesh_size_tmp)
        print("y_mesh_size_tmp", y_mesh_size_tmp)

        x_min_y_min = [grid_bbox[0], grid_bbox[1]]
        x_max_y_max = [grid_bbox[2], grid_bbox[3]]

        x_min_y_min_g_id_generator = list(point_to_g_id(point=x_min_y_min, mesh_size_x=x_mesh_size_tmp, mesh_size_y=y_mesh_size_tmp, x_grid_origin=x_grid_origin, y_grid_origin=y_grid_origin, grid_precision=grid_precision))
        print('x_min_y_min_g_id_generator', x_min_y_min_g_id_generator)
        # if there is more than 1 g_id then x_min_y_min is at tile intersection, then we don't have to adapt x_mesh_size and y_mesh_size
        # point x_min y_min
        grid_x_min_y_min = g_id_to_point(g_id=x_min_y_min_g_id_generator[-1], mesh_size_x=x_mesh_size_tmp, mesh_size_y=y_mesh_size_tmp, position='SW', x_grid_origin=x_grid_origin, y_grid_origin=y_grid_origin)
        grid_width += grid_bbox[0] - grid_x_min_y_min[0]
        grid_height += grid_bbox[1] - grid_x_min_y_min[1]
        print(grid_x_min_y_min)
        print("second", grid_width, grid_height, grid_x_min_y_min)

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
        grid_width += grid_bbox[2] - grid_x_max_y_max[0]
        grid_height += grid_bbox[3] - grid_x_max_y_max[1]
        print("x_max_y_max", x_max_y_max)
        print("x_max_y_max_g_id_generator", x_max_y_max_g_id_generator)
        print("grid_x_max_y_max", grid_x_max_y_max)
        print("third", grid_width, grid_height, grid_bbox[1] - grid_x_max_y_max[1])



        if grid_type == "nb mesh":
            # in this case mesh size are square then we choose max value
            max_mesh_size = max([grid_width, grid_height])
            x_mesh_size = max_mesh_size / x_nb_mesh
            y_mesh_size = max_mesh_size / y_nb_mesh
        elif grid_type == "mesh size":
            print(grid_width, grid_height)
            x_nb_mesh = int(grid_width / x_mesh_size)
            y_nb_mesh = int(grid_height / y_mesh_size)

        # compute g_id bbox [do not use x_min_y_min_g_id_generator because they are built with x_mesh_size_tmp
        # and y_mesh_size_tmp]
        x_min_y_min_g_id = point_to_g_id(
            point=x_min_y_min,
            mesh_size_x=x_mesh_size,
            mesh_size_y=y_mesh_size,
            x_grid_origin=x_grid_origin,
            y_grid_origin=y_grid_origin,
            grid_precision=grid_precision
        )
        x_max_y_max_g_id = point_to_g_id(
            point=x_max_y_max,
            mesh_size_x=x_mesh_size,
            mesh_size_y=y_mesh_size,
            x_grid_origin=x_grid_origin,
            y_grid_origin=y_grid_origin,
            grid_precision=grid_precision
        )
        g_id_bbox = list(x_min_y_min_g_id)[-1] + list(x_max_y_max_g_id)[0]


            # TODO add grid precision value on mesh size and co (if necessary)
            # DONE faut il le faire sur les x_min y_min et x_max y_max ? (pour le moment on a juste codé x_min y_min) ?
            # DONE  pour que ça colle avec x_origin_grid :  calculer la distance en x entre bbox NW et le bord de g_id_max et l'ajouter à x_mesh_size (peut être faut il diviser l'ajout par le nombre de maille voulue)
            # DONE pour que ça colle avec y_origin_grid : calculer la distance en y entre bbox NW et le bord de gid_amx et l'ajouter à y_mesh_size (peut être faut il diviser l'ajout par le nombre de maille voulue)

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

    @property
    def geolayer(self, name="grid"):

        if self._geolayer is None:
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
        print(self.grid_g_id_bbox)
        print("g_id_min ", g_id_x_min, g_id_y_min)
        print("g_id_max ", g_id_x_max, g_id_y_max)
        print("len x", len(range(g_id_x_min, g_id_x_max+1)))
        print("len y", len(range(g_id_x_min, g_id_x_max+1)))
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
                            "coordinates": geoformat.bbox_to_polygon_coordinates(bbox=self._grid_bbox)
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

    # g = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_mesh_size=1, y_mesh_size=1)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g.geolayer))
    # print(g.geolayer['metadata']["name"])
    # g.draw()


    # g2 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_mesh_size=1, y_mesh_size=1, x_grid_origin=-10.5, y_grid_origin=-10.5)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g2.geolayer))
    # print(g2.geolayer['metadata']["name"])
    # g2.draw()

    # g3 = Grid(grid_bbox=(-10, -10, 10, 10), x_nb_mesh=2, y_nb_mesh=2)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g3.geolayer))
    # print(g3.metadata)
    # g3.draw(include_grid_bbox=False, graticule=True)


    # g4 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=-1, y_grid_origin=1)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g4.geolayer))
    # print(g4.metadata)
    # g4.draw(include_grid_bbox=True, graticule=True)
    #

    # BUG grid 3x3 instead 2x2
    # g5 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=-9, y_grid_origin=-9)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g5.geolayer))
    # print(g5.metadata)
    # g5.draw(include_grid_bbox=True, graticule=True)

    # BUG grid 4x4 instead 2x2
    # g6 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=9, y_grid_origin=9)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g6.geolayer))
    # print(g6.metadata)
    # g6.draw(include_grid_bbox=True, graticule=True)

    # BUG 3x3 instead of 2x2
    # g7 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=-9, y_grid_origin=9)
    # from geoformat import print_features_data_table
    # print(print_features_data_table(geolayer=g7.geolayer))
    # print(g7.metadata)
    # g7.draw(include_grid_bbox=True, graticule=True)

    # BUG 3x3 instead of 2x2
    g8 = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_nb_mesh=2, y_nb_mesh=2, x_grid_origin=9, y_grid_origin=-9)
    from geoformat import print_features_data_table
    print(print_features_data_table(geolayer=g8.geolayer))
    print(g8.metadata)
    g8.draw(include_grid_bbox=True, graticule=True)

    # print('oui', list(point_to_g_id(point=[-10.50, -10.5], mesh_size_x=10.5, mesh_size_y=10.5, x_grid_origin=-1, y_grid_origin=1)))

    # TODO faire les meme tests que pour les parametres x_nb_mesh et y_nb_mesh mais pour les parametres mesh_size
    # TODO mettre à jour la variable grid_bbox (attention self._grid_bbox est utilisé dans draw(), geolayer() et en input de _define_mesh_size_and_nb_mesh_and_grid_g_id_bbox
    # TODO pour chaque méthode ecrire les cas de test et faire les test avec pytest
    # TODO unifier mesh_size_x, mesh_size_y ou x_mesh_size, y_mesh_size on penchera plutot pour mesh_size_x, mesh_size_y Du général au
    # TODO faire un point sur la notion de precision : grid_precision c'est l'output qui compte les input ne doivent pas
    # TODO etre notifié (si l'input a une precision supérieure)