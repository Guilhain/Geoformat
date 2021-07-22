from tests.test_all import test_function
from geoformat_lib.geoprocessing.simplify.visvalingam import visvalingam

from tests.data.coordinates import (
    point_coordinates,
    linestring_coordinates,
    polygon_coordinates
)


visvalingam_parameters = {
    # # TODO update good area values
    # 0: {
    #     'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
    #     'tolerance': 0.59,
    #     'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [7, 1.5], [8, 3.2]]
    # },
    # 1: {
    #     'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
    #     'tolerance': 1.01,
    #     'return_value': [[1, 3], [3, 1], [7, 1.5], [8, 3.2]]
    # },
    # 2: { # test triangle before
    #     'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5]],
    #     'tolerance': 7.3,
    #     'return_value': [[1, 3.5], [1.5, 5]]
    # },
    # 3: {# test triangle after
    #     'coordinate_list': [[1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]],
    #     'tolerance': 7.3,
    #     'return_value': [[1.5, 5], [1, 3.5]]
    # },
    # TODO test triangle before AND triangle AFTER at same point
    4: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [4, 0]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [4, 0]]
    },
    # 5: {
    #     'coordinate_list': [[4, 0], [1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]],
    #     'tolerance': 7.3,
    #     'return_value': [[4, 0], [1, 3.5]]
    # }
    # 4: {
    #     'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
    #     'tolerance': 2.5,
    #     'return_value': None
    # },
    # 5: {
    #     'coordinate_list': [],
    #     'tolerance': 2.5,
    #     'return_value': None
    # },
    # 6: {
    #     'coordinate_list': point_coordinates,
    #     'tolerance': 2.5,
    #     'return_value': None
    # },
    # 7: {
    #     'coordinate_list': linestring_coordinates,
    #     'tolerance': 2.5,
    #     'return_value': None
    # },
    # 8: {
    #     'coordinate_list': [[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
    #     'tolerance': 0,
    #     'return_value': [[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]]
    # },
}


def test_all():

    # visvalingam
    print(test_function(visvalingam, visvalingam_parameters))

if __name__ == '__main__':
    test_all()


    import geoformat
    coordinates_list = [[4, 0], [1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]]

    feature_point_list = []
    for i_point, point in enumerate(geoformat.coordinates_to_point(coordinates_list)):
        feature_point = {"geometry": {"type": "Point", "coordinates": point}, "attributes": {"idx": i_point}}
        feature_point_list.append(feature_point)

    geolayer_point = geoformat.feature_list_to_geolayer(feature_list=feature_point_list, geolayer_name='points')


    feature = {"geometry": {"type": "LineString", "coordinates":coordinates_list }}

    geolayer = geoformat.feature_list_to_geolayer(feature_list=[feature], geolayer_name='linestring_to_test')


    grid_index = geoformat.create_grid_index(geolayer=geolayer, mesh_size=1, x_grid_origin=0, y_grid_origin=0)
    grid_geolayer = geoformat.grid_index_to_geolayer(grid_index=grid_index)

    path = '/home/gaverlant/PycharmProjects/GAV/Geoformat'
    geoformat.geolayer_to_geojson(geolayer=geolayer_point, path=path, add_extension=True, overwrite=True)
    geoformat.geolayer_to_geojson(grid_geolayer, path=path, add_extension=True, overwrite=True)
    geoformat.geolayer_to_geojson(geolayer, path=path, add_extension=True, overwrite=True)