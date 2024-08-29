from geoformat.conversion.bbox_conversion import bbox_to_polygon_coordinates
from geoformat.index.geometry.grid import (
    point_to_g_id,
    g_id_to_bbox,
)
from geoformat.draw.draw import draw_geolayer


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

    def __init__(self, grid_bbox, x_mesh_size, y_mesh_size, x_grid_origin=0., y_grid_origin=0., grid_precision=None):

        self._grid_bbox = grid_bbox
        assert isinstance(x_grid_origin, (float, int))
        assert isinstance(y_grid_origin, (float, int))
        self._x_grid_origin = self._grid_bbox[0]
        self._y_grid_origin = self._grid_bbox[1]

        # self._x_width = self._grid_bbox[2] - self._grid_bbox[0]
        # self._y_width = self._grid_bbox[3] - self._grid_bbox[1]
        self._x_mesh_size = x_mesh_size
        self._y_mesh_size = y_mesh_size
        # assert self._x_width % self._x_mesh_size == 0, "when divide x bbox width by x_mesh_size it must be a whole number"
        # assert self._y_width % self._y_mesh_size == 0, "when divide y bbox width by y_mesh_size it must be a whole number"

        self._g_id_min =
        self._g_id_max =
        self._x_nb_mesh = int(self._x_width / self._x_mesh_size)
        self._y_nb_mesh = int(self._y_width / self._y_mesh_size)

        if grid_precision is None:
            # deduce precision from bbox value and mesh_size
            grid_precision = max([deduce_float_width_precision(value)[1] for value in (list(grid_bbox) + [float(x_mesh_size), float(y_mesh_size)])])
        assert isinstance(grid_precision, int), "grid_precision must be integer"
        assert grid_precision >= 0, "grid_precision cannot be negative"
        self._grid_precision = grid_precision

        self._geolayer = None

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

        return point_to_g_id(point=vertex, mesh_size=)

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
            bbox_width_precision = [deduce_float_width_precision(float_value=bbox_value) for bbox_value in self.grid_bbox]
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
            "grid_bbox": self.grid_bbox,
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

        return self._grid_bbox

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

        for g_id_x in range(self.x_nb_mesh):
            for g_id_y in range(self.y_nb_mesh):
                yield (g_id_x, g_id_y)


    def draw(self, graticule=False):
        return draw_geolayer(geolayer=self.geolayer, graticule=graticule)


def ceate_grid_with_mesh_size():

    ...

def create_grid_with_nb_mesh():

    ...

if __name__ == "__main__":

    g = Grid(grid_bbox=(-10.50, -10.50, 10.50, 10.50), x_mesh_size=1, y_mesh_size=1)
    from geoformat import print_features_data_table
    print(print_features_data_table(geolayer=g.geolayer))
    print(g.metadata)
    g.draw()

    # TODO faire un point sur la notion de precision : grid_precision c'est l'output qui compte les input ne doivent pas
    # TODO etre modifiées (si l'input a une precision supérieure)