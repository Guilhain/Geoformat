import logging
import multiprocessing
import multiprocessing.pool
import time
from tqdm import tqdm

import numpy as np
from PIL import Image

from geoformat.obj.geometries.geometry import Bbox, bbox_union
from geoformat.obj.index.geometry.grid import IndexSpatialGrid

from geoformat.geoprocessing.connectors.operations import coordinates_to_bbox

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

logger = logging.getLogger(__name__)

def time_decorator(foo):
    """
    Return executing time for given function or method
    """
    def wrapper(*args, **kwargs):
        now = time.time()
        result = foo(*args, **kwargs)
        print(foo.__name__, time.time() - now)

        return result

    return wrapper

def g_id_determine_satus_and_update_death_point_to_scan(g_id_status: tuple, g_id_neighbor_status: dict):
    """
    from g_id status (dead or alive) and neighbor status (dict that include neighbor status) determine if point g_id
    become alive or death.
    :param: g_id_status
    :param: g_id_neighbor_status
    :return: g_id status
    """
    count_death = 0
    count_alive = 0

    # loop on neighbor and count alive and death in neighborhood
    for g_id_neighbor, status in g_id_neighbor_status.items():
        if status is True:
            count_alive += 1
        else:
            count_death += 1

    # if g_id is alive
    if g_id_status is True:
        if count_alive == 2 or count_alive == 3:
            new_status = True
        else:
            new_status = False
    # if g_id is dead
    else:
        if count_alive == 3:
            new_status = True
        else:
            new_status = False

    return new_status

def g_id_neighbor(g_id, nb_mesh=1):
    """
    Return neighbor to given g_id you can choose distance between g_id.

    :param g_id: g_id
    :param nb_mesh: search distance (expressed in number of meshes)
    :return:
    """
    (x_g_id, y_g_id) = g_id

    x_min = x_g_id - nb_mesh
    x_max = x_g_id + nb_mesh + 1
    y_min = y_g_id - nb_mesh
    y_max = y_g_id + nb_mesh + 1
    for x_g_id in range(x_min, x_max):
        for y_g_id in range(y_min, y_max):
            neighbor_g_id = x_g_id, y_g_id
            if neighbor_g_id != g_id:
                yield neighbor_g_id

def g_id_neighbor_status(grid_index, g_id, nb_mesh=1):
    """
    Return g_id neighbour if exists in given grid index at a distance of n mesh.

    :param grid_index: grid index.
    :param g_id: mesh grid id.
    :param nb_mesh: distance to find neighbour in mesh unit.
    :return: generator of g_id neighbour.
    """
    g_id_neighbor_status = {}
    for neighbor_g_id in g_id_neighbor(g_id, nb_mesh=nb_mesh):
        if neighbor_g_id in grid_index:
            status = True  # 'alive'
        else:
            status = False  # 'death'
        g_id_neighbor_status[neighbor_g_id] = status

    return g_id_neighbor_status


def next_step_g_id_status(grid_index, g_id, g_id_actual_status):
    """
    For g_id determine next step status

    :param grid_index: grid index
    :param g_id: g_id that we want to ask
    :param g_id_actual_status: g_id status
    :return: new g_id status and dict with neighbor status
    """
    neighbor_status = g_id_neighbor_status(grid_index=grid_index, g_id=g_id)
    new_g_id_status = g_id_determine_satus_and_update_death_point_to_scan(g_id_actual_status, neighbor_status)

    return new_g_id_status, neighbor_status


def next_step_alive_g_id(grid_index, g_id):
    """
    determine next step for alive g_id and return death neighbor

    :param grid_index:
    :param g_id:
    :return:
        new_g_id_status : new status for given g_id,
        neighbor_death_status: list with death neighbor for given g_id
    """
    new_g_id_status, neighbor_status = next_step_g_id_status(grid_index, g_id=g_id, g_id_actual_status=True)
    neighbor_death_status = [g_id for g_id, status in neighbor_status.items() if status is False]

    return new_g_id_status, neighbor_death_status

def next_step_neighbor_death_g_id(grid_index, g_id):
    """
    determine next step for alive g_id and return death neighbor

    :param grid_index:
    :param g_id:
    :return:
        new_g_id_status : new status for given g_id,
        neighbor_death_status: list with death neighbor for given g_id
    """
    new_g_id_status, neighbor_status = next_step_g_id_status(grid_index=grid_index, g_id=g_id, g_id_actual_status=False)

    return new_g_id_status

def check_alive_g_id_multithreading_process(grid_index):

    n_cpu = multiprocessing.cpu_count()
    with multiprocessing.pool.ThreadPool(n_cpu) as pool:
        instances = [(g_id, pool.apply_async(func=next_step_alive_g_id, args=[grid_index, g_id]))
                     for g_id in grid_index]
        results = [(g_id, instance.get()) for g_id, instance in instances]

    return results


def check_alive_g_id_multiprocessing_process(grid_index):
    n_cpu = multiprocessing.cpu_count()
    with multiprocessing.Pool(n_cpu) as pool:
        instances = [(g_id, pool.apply_async(func=next_step_alive_g_id, args=[grid_index, g_id]))
                     for g_id in grid_index]
        results = [(g_id, instance.get()) for g_id, instance in instances]

    return results

def check_alive_g_id_multiprocessing(grid_index):

    death_point_to_scan = set()
    alive_vertex = set()

    result = check_alive_g_id_multiprocessing_process(grid_index=grid_index)

    for g_id, instance in result:
        new_g_id_status, neighbor_death_status = instance
        death_point_to_scan.update(neighbor_death_status)
        if new_g_id_status is True:
            alive_vertex.update([g_id])

    return alive_vertex, death_point_to_scan


def check_alive_g_id_multithreading(grid_index):
    death_point_to_scan = set()
    alive_vertex = set()

    result = check_alive_g_id_multithreading_process(grid_index=grid_index)

    for g_id, instance in result:
        new_g_id_status, neighbor_death_status = instance
        death_point_to_scan.update(neighbor_death_status)
        if new_g_id_status is True:
            alive_vertex.update([g_id])

    return alive_vertex, death_point_to_scan


def check_alive_g_id_seq(grid_index):
    alive_vertex = set()
    death_point_to_scan = set()
    for g_id in grid_index:
        new_g_id_status, neighbor_death_status = next_step_alive_g_id(grid_index=grid_index, g_id=g_id)
        death_point_to_scan.update(neighbor_death_status)
        if new_g_id_status is True:
            alive_vertex.update([g_id])

    return alive_vertex, death_point_to_scan


def check_death_g_id_seq(grid_index, alive_vertex, death_point_to_scan):

    # scan neighbor death vertex to know if they become alive
    for death_g_id_neighbor in death_point_to_scan:
        new_death_g_id_neighbor_status = next_step_neighbor_death_g_id(
            grid_index=grid_index,
            g_id=death_g_id_neighbor
        )
        if new_death_g_id_neighbor_status is True:
            alive_vertex.update([death_g_id_neighbor])

    return alive_vertex


def check_death_g_id_multiprocessing_process(grid_index, death_point_to_scan):

    n_cpu = multiprocessing.cpu_count()
    with multiprocessing.Pool(n_cpu) as pool:
        instances = [(death_g_id_neighbor, pool.apply_async(func=next_step_neighbor_death_g_id, args=[grid_index, death_g_id_neighbor]))
                     for death_g_id_neighbor in death_point_to_scan]
        results = [(g_id, instance.get()) for g_id,  instance in instances]

    return results


def check_death_g_id_multithreading_process(grid_index, death_point_to_scan):

    n_cpu = multiprocessing.cpu_count()
    with multiprocessing.pool.ThreadPool(n_cpu) as pool:
        instances = [(death_g_id_neighbor, pool.apply_async(func=next_step_neighbor_death_g_id, args=[grid_index, death_g_id_neighbor]))
                     for death_g_id_neighbor in death_point_to_scan]
        results = [(g_id, instance.get()) for g_id,  instance in instances]

    return results

def check_death_g_id_multiprocessing(grid_index, alive_vertex, death_point_to_scan):

    result = check_death_g_id_multiprocessing_process(grid_index, death_point_to_scan)
    for death_g_id_neighbor, new_death_g_id_neighbor_status in result:
        if new_death_g_id_neighbor_status is True:
            alive_vertex.update([death_g_id_neighbor])

    return alive_vertex

def check_death_g_id_multithreading(grid_index, alive_vertex, death_point_to_scan):

    result = check_death_g_id_multiprocessing_process(grid_index, death_point_to_scan)
    for death_g_id_neighbor, new_death_g_id_neighbor_status in result:
        if new_death_g_id_neighbor_status is True:
            alive_vertex.update([death_g_id_neighbor])

    return alive_vertex


class ConwayGrid:

    def __init__(self, x_grid_origin=0, y_grid_origin=0, grid_resolution=1):

        self._index = set()
        self.x_grid_origin = x_grid_origin
        self.y_grid_origin = y_grid_origin
        self.bbox = Bbox(())

    def __iter__(self):

        # init dead point to scan
        self.first_iteration = True

        return self

    def __next__(self):
        if self.first_iteration is True:
            self.first_iteration = False
        else:
            self.next_step(parallelism='seq')  # seq or multithreading or multiprocessing

        return self

    def next_step(self, parallelism):
        """
        recompute grid_index8 to next step
        """
        if parallelism == 'seq':
            check_alive_g_id = check_alive_g_id_seq
            check_death_g_id = check_death_g_id_seq
        elif parallelism == 'multithreading':
            check_alive_g_id = check_alive_g_id_multithreading
            check_death_g_id = check_death_g_id_multithreading
        elif parallelism == 'multiprocessing':
            check_alive_g_id = check_alive_g_id_multiprocessing
            check_death_g_id = check_death_g_id_multiprocessing
        else:
            raise Exception

        # first check g_id in index and return new alive g_id and death neighbor to check
        alive_vertex, death_point_to_scan = check_alive_g_id(grid_index=self._index)
        # check death neighbor check if there are new alive point
        alive_vertex = check_death_g_id(grid_index=grid_index, alive_vertex=alive_vertex, death_point_to_scan=death_point_to_scan)

        # rewrite _index
        self._index = set()
        for g_id in alive_vertex:
            self.add_vertex(vertex=g_id)

    def add_vertex(self, vertex):
        """
        add vertex to ConwayGrid grid_index
        """
        vertex_bbox = Bbox(coordinates_to_bbox(coordinates=vertex))
        self.bbox = bbox_union(self.bbox, vertex_bbox)
        self._index.update([vertex])

    def make_array(self, x_array_length=None, y_array_length=None):
        """
        Convert grid_index to numpy array
        """
        if x_array_length is None:
            x_array_length = self.bbox.x_max - self.x_grid_origin + 1
        if y_array_length is None:
            y_array_length = self.bbox.y_max - self.y_grid_origin + 1

        array = np.zeros([y_array_length, x_array_length], dtype=bool)
        # add alive g_id
        for g_id in self._index:
            g_id_x, g_id_y = g_id
            # rewrite g_id_y because image origin is at x_min y_max
            g_id_y = y_array_length - g_id_y
            if (g_id_x >= x_array_length or g_id_x < 0) or (g_id_y >= y_array_length or g_id_y < 0):
                pass
            else:
                self.last_g_id = (g_id_y, g_id_x)
                array[g_id_y, g_id_x] = True

        return array

    def make_image(self, width=1024, height=720):
        """
        Convert grid index to Image object
        """
        array = self.make_array(x_array_length=width, y_array_length=height)
        im = Image.fromarray(array)
        return im

    def write_image(self, filename="filename.gif"):
        """
        Convert grid index and store to image file
        """
        im = self.make_image()
        im.save(filename)


def create_gif(gif_name, conway_grid, nb_frame, width, height):
    """
    Make gif with a conway grid we have to determine a width and height (for gif) and the number of frames in gif
    (a frame = 1 iteration of conway grid)
    """
    def loop_on_conway_grid(conway_grid, nb_frame, width, height):
        frame_array = [None] * nb_frame
        for i_ite, ite in tqdm(enumerate(conway_grid)):
            img = conway_grid.make_image(width, height)
            frame_array[i_ite] = img
            if i_ite == nb_frame - 1:
                break

        return frame_array

    frame_array = loop_on_conway_grid(conway_grid, nb_frame, width, height)
    frame_array[0].save(gif_name, format='GIF', save_all=True, append_images=frame_array[1:], loop=0)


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

    arr = conway_grid.make_array()

    # four blinker
    conway_grid.add_vertex((50, 50))
    conway_grid.add_vertex((51, 50))
    conway_grid.add_vertex((52, 50))
    conway_grid.add_vertex((53, 50))
    conway_grid.add_vertex((54, 50))

    nb_frame = 100
    create_gif(gif_name='first_try.gif', conway_grid=conway_grid, nb_frame=nb_frame, width=70, height=70)

    # # add random points
    # import geoformat
    #
    # conway_grid_random = ConwayGrid()
    # for i in range(1000):
    #     conway_grid_random.add_vertex(
    #         tuple([int(v) for v in geoformat.random_point(bbox=(25, 25, 75, 75), nb_round=0)]))
    #
    # nb_frame = 10
    # create_gif(gif_name='array.gif', conway_grid=conway_grid_random, nb_frame=nb_frame, width=100, height=100)
