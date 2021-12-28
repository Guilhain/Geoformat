import time

import geoformat
from geoformat.conversion.bbox_conversion import bbox_to_polygon_coordinates
from geoformat.geoprocessing.geoparameters.bbox import point_bbox_position
from geoformat.obj.geolayer.geolayer import Geolayer
from geoformat.obj.feature.feature import Feature

import matplotlib.animation as animation

class IndexSpatialGrid:

    def __init__(self, mesh_size, x_grid_origin=0., y_grid_origin=0., grid_precision=None):

        self.mesh_size = mesh_size
        self.x_grid_origin = x_grid_origin
        self.y_grid_origin = y_grid_origin
        self.grid_precision = grid_precision

        if self.grid_precision:
            self.mesh_size = round(self.mesh_size, self.grid_precision)
            self.x_grid_origin = round(self.x_grid_origin, self.grid_precision)
            self.y_grid_origin = round(self.y_grid_origin, self.grid_precision)

        self._index = {}

    def __iter__(self):
        self.g_id_iter = iter(self._index)
        return self

    def __next__(self):

        return next(self.g_id_iter)

    def insert_feature(self, i_feat, bbox):

        for g_id in self.bbox_to_g_id(bbox=bbox):
            pass

    def delete_feature(self, i_feat, bbox):

        pass

    def point_to_g_id(self, point):
        """
        This function return grid id (g_id) for a given point.

        :param point: coordinates of point.

        :param mesh_size: size of mesh.
        :param x_grid_origin: coordinate in x of grid origin point.
        :param y_grid_origin: coordinate in y of grid origin point.
        :param grid_precision: precision of grid is the number of digits after the decimal point that we want keep.
        :return: a generator of g_id that intersects input point.
        """
        bbox = point + point

        for g_id in self.bbox_to_g_id(bbox):
            yield g_id

    def g_id_to_point(self, g_id, position='center'):
        """
        This function return a coordinates point to given g_id (g_id). Obviously since it is a grid, the position of the
        point can be specified between this values ('center', 'NE', 'NW', 'SE',  'SW').

        If the grid origin is different to 0. you have to indicate the origin's coordinates (x_grid_origin or y_grid_origin)

        :param g_id: g_id you want to get the point of.
        :param mesh_size: size of mesh.
        :param position: position of point in mesh (allowed values are ('center', 'NE', 'NW', 'SE',  'SW')).
        :param x_grid_origin: x coordinates of grid origin.
        :param y_grid_origin: y coordinates of grid origin.
        :param grid_precision: precision of grid is the number of digits after the decimal point that we want keep.
        :return: point coordinates.
        """
        x_min, y_min, x_max, y_max = self.g_id_to_bbox(g_id)
        position_upper = position.upper()

        if position_upper == 'CENTER':
            x, y = (x_min + x_max) / 2., (y_min + y_max) / 2.
        elif position_upper == 'NE':
            x, y = x_max, y_max
        elif position_upper == 'NW':
            x, y = x_min, y_max
        elif position_upper == 'SE':
            x, y = x_max, y_min
        elif position_upper == 'SW':
            x, y = x_min, y_min
        else:
            raise Exception('ERROR position must be a value between (CENTER, NE, NW, SE or SW)')

        if self.x_grid_origin != 0. or self.y_grid_origin != 0.:
            x += self.x_grid_origin
            y += self.y_grid_origin

        if self.grid_precision:
            x, y = round(x, self.grid_precision), round(y, self.grid_precision)

        return x, y

    def bbox_to_g_id(self, bbox):
        """
        This function allow to find, with bbox coordinates, grid index identifier (g_id) to witch it begins.

        :param bbox: [list/tuple] bbox.
        :param mesh_size: [int] mesh size.
        :param x_grid_origin: x-coordinates of the original point from which the index is constructed.
        :param y_grid_origin: y-coordinates of the original point from which the index is constructed.
        :param grid_precision: precision of grid is the number of digits after the decimal point that we want keep.
        :return: g_id: generator of grid id (g_id) that bbox intersects.
        """

        (x_min, y_min, x_max, y_max) = bbox
        # gives x_g_id, y_g_id for bbox extremity
        id_x_min = int((x_min - self.x_grid_origin) / self.mesh_size)
        if x_min - self.x_grid_origin < 0:
            id_x_min -= 1
        id_x_max = int((x_max - self.x_grid_origin) / self.mesh_size)
        if x_max - self.x_grid_origin < 0:
            id_x_max -= 1
        id_y_min = int((y_min - self.y_grid_origin) / self.mesh_size)
        if y_min - self.y_grid_origin < 0:
            id_y_min -= 1
        id_y_max = int((y_max - self.y_grid_origin) / self.mesh_size)
        if y_max - self.y_grid_origin < 0:
            id_y_max -= 1

        # recuperate g_id and bbox associate
        g_id_min = (id_x_min, id_y_min)
        g_id_max = (id_x_max, id_y_max)
        bbox_g_id_min = self.g_id_to_bbox(g_id_min)
        bbox_g_id_max = self.g_id_to_bbox(g_id_max)

        # test point position for x_min, y_min if point touch boundary we must change id_x_min and/or id_y_min
        point_position, point_direction = point_bbox_position((x_min, y_min), bbox_g_id_min)
        if point_position.upper() == 'BOUNDARY':  # 'Boundary':
            if point_direction.upper() == 'S':
                id_y_min += - 1
            if point_direction.upper() == 'W':
                id_x_min += - 1
            if point_direction.upper() == "NW":
                id_x_min += - 1
            if point_direction.upper() == "SW":
                id_x_min += - 1
                id_y_min += - 1
            if point_direction.upper() == "SE":
                id_y_min += - 1

        # test point position for x_max, y_max if point touch boundary we must change id_x_max and/or id_y_max
        point_position, point_direction = point_bbox_position((x_max, y_max), bbox_g_id_max)

        if point_position == 'Boundary':
            if point_direction == 'N':
                id_y_max += 1
            if point_direction == 'E':
                id_x_max += 1
            if point_direction == "NE":
                id_x_max += 1
                id_y_max += 1
            if point_direction == "NW":
                id_y_max += 1
            if point_direction == "SE":
                id_x_max += 1

        # double loop sendind all g_id intersecting bbox
        for x_step in range(id_x_min, id_x_max + 1):
            for y_step in range(id_y_min, id_y_max + 1):
                yield (x_step, y_step)

    def g_id_to_bbox(self, g_id):
        """
        This fucntion return the bbox associate to a given g_id (grid id).
        If the grid origin is different to 0. you have to indicate the origin's coordinates (x_grid_origin or y_grid_origin)

        :param g_id: grid mesh identifier.
        :param mesh_size: size of mesh.
        :param x_grid_origin: coordinate in x of grid origin point.
        :param y_grid_origin: coordinate in y of grid origin point.
        :param grid_precision: precision of grid is the number of digits after the decimal point that we want keep.
        :return: bbox of g_id.
        """

        (x_id, y_id) = g_id
        x_id, y_id = float(x_id), float(y_id)
        bbox_x_min = x_id * self.mesh_size
        bbox_x_max = (x_id + 1) * self.mesh_size
        bbox_y_min = y_id * self.mesh_size
        bbox_y_max = (y_id + 1) * self.mesh_size

        if self.x_grid_origin != 0. or self.y_grid_origin != 0.:
            bbox_x_min = self.x_grid_origin + bbox_x_min
            bbox_x_max = self.x_grid_origin + bbox_x_max
            bbox_y_min = self.y_grid_origin + bbox_y_min
            bbox_y_max = self.y_grid_origin + bbox_y_max

        if self.grid_precision:
            return round(bbox_x_min, self.grid_precision), round(bbox_y_min, self.grid_precision), round(bbox_x_max,
                                                                                                         self.grid_precision), round(
                bbox_y_max, self.grid_precision)
        else:
            return bbox_x_min, bbox_y_min, bbox_x_max, bbox_y_max

    def g_id_neighbor_in_grid_index(self, g_id, nb_mesh=1, g_id_include=True):
        """
        Return g_id neighbour if exists in given grid index at a distance of n mesh.

        :param g_id: mesh grid id.
        :param grid_index: grid index.
        :param nb_mesh: distance to find neighbour in mesh unit.
        :param g_id_include: if True output will return g_id value (input parameter).
        :return: generator of g_id neighbour.
        """
        (x_g_id, y_g_id) = g_id

        x_min = x_g_id - nb_mesh
        x_max = x_g_id + nb_mesh + 1
        y_min = y_g_id - nb_mesh
        y_max = y_g_id + nb_mesh + 1
        for x_g_id in range(x_min, x_max):
            for y_g_id in range(y_min, y_max):
                neighbor_g_id = x_g_id, y_g_id
                if neighbor_g_id in self._index:
                    # if neighbor g_id is same that g_id and g_id_include is False we pass
                    if g_id_include is False and neighbor_g_id == g_id:
                        pass
                    else:
                        yield neighbor_g_id

    def grid_index_to_geolayer(self, name='grid_index', crs=None, features_serialize=False):
        """
        Create geolayer associate to grid index.

        :param grid_index: reference grid index
        :param name: name of geolayer
        :param crs: coordinates reference system
        :param features_serialize: True feature will be serialized / False feature are not serializes
        :return:  geolayer associate to grid index
        """

        g_id_geolayer = Geolayer(name=name, crs=crs)

        # create field
        # geolayer['metadata']['fields'] = {'g_id': {'type': 'String', 'width': 254, 'index': 0},
        #                                   'i_feat_list': {'type': 'IntegerList', 'index': 1}}
        g_id_geolayer.create_field(field_name='g_id', field_type='String', width=254)
        g_id_geolayer.create_field(field_name='i_feat_list', field_type='IntegerList')

        # add feature
        for g_id in self._index:
            # create g_id Feature
            g_id_attributes = {'g_id': g_id, 'i_feat_list': self._index[g_id]}
            g_id_geometry = {
                    'type': 'Polygon',
                    'coordinates': bbox_to_polygon_coordinates(self.g_id_to_bbox(g_id))
                }
            g_id_feature = Feature(attributes=g_id_attributes, geometry=g_id_geometry)
            g_id_geolayer.add_feature(g_id_feature)


        return geoformat

        # for i_feat, g_id in enumerate(self._index):
        #     feature = {
        #         'attributes': {'g_id': g_id, 'i_feat_list': grid_index['index'][g_id]},
        #         'geometry': {
        #             'type': 'Polygon',
        #             'coordinates': bbox_to_polygon_coordinates(
        #                 g_id_to_bbox(
        #                     g_id,
        #                     mesh_size=grid_index['metadata']['mesh_size'],
        #                     x_grid_origin=grid_index['metadata']['x_grid_origin'],
        #                     y_grid_origin=grid_index['metadata']['y_grid_origin']
        #                 )
        #             )
        #         }
        #     }
        #
        #     if features_serialize:
        #         feature = feature_serialize(feature)
        #
        #     geolayer['features'][i_feat] = feature
        #
        # return geolayer

def time_decorator(foo):

    def wrapper(*args, **kwargs):
        now = time.time()
        foo(*args, **kwargs)
        print(time.time()-now)
    return wrapper


class G_id:

    def __init__(self, vertex, status):

        self.vertex = vertex
        self.status = status

    def g_id_neighbor(self, nb_mesh=1):

        (x_g_id, y_g_id) = self.vertex

        x_min = x_g_id - nb_mesh
        x_max = x_g_id + nb_mesh + 1
        y_min = y_g_id - nb_mesh
        y_max = y_g_id + nb_mesh + 1
        for x_g_id in range(x_min, x_max):
            for y_g_id in range(y_min, y_max):
                neighbor_g_id = x_g_id, y_g_id
                if neighbor_g_id != self.vertex:
                    yield neighbor_g_id


class ConwayGrid:

    def __init__(self, x_grid_origin=-0.5, y_grid_origin=-0.5, grid_resolution=1):

        self._index = set()
        self.x_grid_origin = x_grid_origin
        self.y_grid_origin = y_grid_origin


    def __iter__(self):

        # init deat point to scan
        self.death_point_to_scan = set()

        return self

    @time_decorator
    def __next__(self):

        self.alive_vertex = set()
        for g_id in self._index:
            neighbor_status = self.g_id_neighbor_status(g_id=g_id)
            new_g_id_status = self.g_id_determine_satus_and_update_death_point_to_scan(True, neighbor_status, update_death_point_to_scan=True)
            if new_g_id_status is True:
                self.alive_vertex.update([g_id])

        # scan neighbor death vertex to know if they become alive
        for death_g_id_neighbor in self.death_point_to_scan:
            death_g_id_neighbor_neighbor_status = self.g_id_neighbor_status(g_id=death_g_id_neighbor)
            new_death_g_id_neighbor_status = self.g_id_determine_satus_and_update_death_point_to_scan(False, death_g_id_neighbor_neighbor_status, update_death_point_to_scan=False)
            if new_death_g_id_neighbor_status is True:
                self.alive_vertex.update([death_g_id_neighbor])

        # rewrite _index
        self._index = set()
        for g_id in self.alive_vertex:
            self.add_vertex(vertex=g_id)

        print(self._index)

        return self

    def add_vertex(self, vertex):

        self._index.update([vertex])


    def g_id_neighbor_status(self, g_id, nb_mesh=1):
        """
        Return g_id neighbour if exists in given grid index at a distance of n mesh.

        :param g_id: mesh grid id.
        :param grid_index: grid index.
        :param nb_mesh: distance to find neighbour in mesh unit.
        :param g_id_include: if True output will return g_id value (input parameter).
        :return: generator of g_id neighbour.
        """
        g_id_neighbor_status = {}
        for neighbor_g_id in self.g_id_neighbor(g_id, nb_mesh=nb_mesh):
            if neighbor_g_id in self._index:
                status = True  # 'alive'
            else:
                status = False  # 'death'
            g_id_neighbor_status[neighbor_g_id] = status

        return g_id_neighbor_status

    def g_id_determine_satus_and_update_death_point_to_scan(self, g_id_status, g_id_neighbor_status, update_death_point_to_scan=False):

        count_death = 0
        count_alive = 0

        for g_id_neighbor, status in g_id_neighbor_status.items():
            if status is True:
                count_alive += 1
            else:
                count_death += 1
                if update_death_point_to_scan is True:
                    self.death_point_to_scan.update([g_id_neighbor])

        if g_id_status is True:
            if count_alive == 2 or count_alive == 3:
                new_status = True
            else:
                new_status = False

        else:
            if count_alive == 3:
                new_status = True
            else:
                new_status = False

        return new_status


def makeMovie(history, filename, trim=False):
    ''' Create the movie from a history of a game of life'''
    # History is the boolean history (non inverted i.e. True = alive)
    # Inversion is done in the colormap
    # Filename should be *.mp4

    FIGSIZE = (16, 9)
    DPI = 240
    LW = 0.5

    if (history.shape[1] > 200):
        USE_IMSHOW = True
    else:
        USE_IMSHOW = False

    # Trim boundaries
    if trim:
        history = history[:, 3:-3, 3:-3]

    # Create the plot and its starting point
    print("Create initial plot")
    my_cmap = plt.get_cmap('gray_r')
    fig = plt.figure(figsize=FIGSIZE, dpi=DPI)
    ax = fig.add_subplot(111)

    if USE_IMSHOW == False:
        # First option : use pcolor
        pc = ax.pcolor(history[0, :, :].T, cmap=my_cmap,
                       edgecolors='cadetblue', linewidths=LW)
    else:
        # Second option : use imshow
        im = ax.imshow(history[0, :, ::-1].T, cmap=my_cmap)

    cnt = ax.text(0.01, 0.99, str(0), color='red', fontsize=30,
                  verticalalignment='top', horizontalalignment='left',
                  transform=ax.transAxes)
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    fig.tight_layout()

    # The function as it is called at the n-th iteration
    # It directly modifies the data within the image
    def update_img(n):
        # Revert and scale from 0-1 to 0-255
        print('Frame ' + str(n))
        if USE_IMSHOW == False:
            new_color = my_cmap(255 * history[n, :, :].T.ravel())
            pc.update({'facecolors': new_color})
        else:
            im.set_data(history[n, :, ::-1].T)
        #
        cnt.set_text(str(n))
        #    # if needed, can modify the field of view
        #    fov =
        #    ax.set_xlim()
        #    ax.set_ylim()

        return True

    # Create the animation and save it
    print("Make animation")
    ani = animation.FuncAnimation(fig, update_img, history.shape[0],
                                  interval=30)  # 30ms per frame
    writer = animation.FFMpegWriter(fps=30, bitrate=5000)
    print("Save movie")
    print(filename)
    ani.save(filename, writer=writer, dpi=DPI)
    print("Saved")










if __name__ == '__main__':


    from tests.data.geolayers import geolayer_fr_dept_data_and_geometry
    from geoformat.obj.geolayer.geolayer import geolayer_dict_to_geolayer_object
    geolayer = geolayer_dict_to_geolayer_object(geolayer_dict=geolayer_fr_dept_data_and_geometry)

    sum_width = 0
    sum_height = 0
    for feature in geolayer:
        bbox = feature.bbox()
        bbox_width = bbox[2] - bbox[0]
        bbox_height = bbox[3] - bbox[1]
        sum_width += bbox_width
        sum_height += bbox_height

    mean_width = sum_width / geolayer.nb_features()
    mean_height = sum_height / geolayer.nb_features()

    mesh_size = max(mean_width, mean_height)

    grid_index = IndexSpatialGrid(mesh_size=mesh_size)
    for i_feat, feature in enumerate(geolayer):
        grid_index.insert_feature(feature, feature.bbox())


    conway_grid = ConwayGrid()

    # clignotant
    conway_grid.add_vertex((5, 5))
    conway_grid.add_vertex((4, 5))
    conway_grid.add_vertex((3, 5))

    # la ruche
    conway_grid.add_vertex((10, 10))
    conway_grid.add_vertex((11, 10))
    conway_grid.add_vertex((12, 10))
    conway_grid.add_vertex((13, 10))
    print(conway_grid._index)

    # add random points
    import geoformat
    conway_grid_100 = ConwayGrid()
    for i in range(100):
        conway_grid_100.add_vertex(tuple([int(v) for v in geoformat.random_point(bbox=(0, 0, 100, 100), nb_round=0)]))


    for i_ite, ite in enumerate(conway_grid_100):
        if i_ite == 100:
            break
