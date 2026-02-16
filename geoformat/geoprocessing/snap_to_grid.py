import geoformat
from geoformat.conversion.coordinates_conversion import (
    format_coordinates,
    coordinates_to_coordinates_dict,
    coordinates_dict_to_coordinates
 )

from tests.data.geometries import MULTIPOLYGON_france_with_corse_and_berre, POINT, LINESTRING, POLYGON, MULTIPOINT, \
    MULTILINESTRING, MULTIPOLYGON, MULTIPOLYGON_3D

from geoformat.index.geometry.grid import (
    point_to_g_id,
    g_id_to_point,
    create_grid_index
)


def snap_vertex(vertex, size):

    new_vertex = None
    for g_id in point_to_g_id(point=vertex, mesh_size=size):
        min_vertex, new_vertex = None, None
        for position in ['SE', 'SW', 'NE', 'NW']:
            g_id_vertex = g_id_to_point(g_id=g_id, mesh_size=size, position=position)
            vertex_distance = geoformat.euclidean_distance(point_a=vertex, point_b=g_id_vertex)
            if vertex_distance == 0:
                new_vertex = g_id_vertex
                break
            else:
                if min_vertex is None:
                    min_vertex = vertex_distance
                    new_vertex = g_id_vertex
                else:
                    if vertex_distance < min_vertex:
                        min_vertex = vertex_distance
                        new_vertex = g_id_vertex
        break

    return new_vertex

def snap_coordinates(coordinates, size, delete_collinear_vertex=False):


    coordinates_index_dict = coordinates_to_coordinates_dict(coordinates=coordinates)

    snaped_coordinates_index_dict = {}
    for key, vertex in coordinates_index_dict.items():
        new_vertex = snap_vertex(vertex=vertex, size=size)
        snaped_coordinates_index_dict[key] = new_vertex

    snaped_coordinates = coordinates_dict_to_coordinates(coordinates_dict=snaped_coordinates_index_dict)
    snaped_coordinate_formated = format_coordinates(
        coordinates_list_tuple=snaped_coordinates,
        delete_duplicate_following_coordinates=True,
        delete_collinear_vertex=delete_collinear_vertex,
    )

    return snaped_coordinate_formated


def snap_to_grid(geometry, size, delete_collinear_vertex=False):

    if geometry["type"] != "GeometryCollection":
        geometry_collection = geoformat.geometry_to_geometry_collection(geometry)
        input_is_geometry_collection = False
    else:
        geometry_collection = geometry
        input_is_geometry_collection = True

    output_geometry = {"type": "GeometryCollection", "geometries": [None] * len(geometry_collection["geometries"])}
    for i_geom, geometry in enumerate(geometry_collection["geometries"]):
        coordinates = geometry["coordinates"]
        coordinates_snap = snap_coordinates(coordinates=coordinates, size=size, delete_collinear_vertex=delete_collinear_vertex)
        snaped_geometry = {"type": geometry["type"], "coordinates": coordinates_snap}
        output_geometry["geometries"][i_geom] = snaped_geometry

    if input_is_geometry_collection is False:
        output_geometry = output_geometry["geometries"][0]

    return output_geometry



    # coordinates_grid_index = create_coordinates_grid_index(coordinates)



if __name__ == '__main__':
    import json

    geometry = {
  "type": "MultiPolygon",
  "coordinates": [
    [[[102.0, 2.0], [103.0, 2.0], [103.0, 3.0], [102.0, 3.0], [102.0, 2.0]]],
    [[[100.0, 0.0], [101.0, 0.0], [101.0, 1.0], [100.0, 1.0], [100.0, 0.0]],
     [[100.2, 0.2], [100.8, 0.2], [100.8, 0.8], [100.2, 0.8], [100.2, 0.2]]]
  ]
}
    geometry = MULTIPOLYGON_france_with_corse_and_berre
    geometry = {"type": "Point", "coordinates": [257439.91, 6077049.5]}
    print(json.dumps(geometry))
    geometry_snap = snap_to_grid(geometry, size=1)

    # vertex geolayer
    feature_list = [{"geometry": {"type": "Point", "coordinates": vertex}} for vertex in geoformat.coordinates_to_point(geometry["coordinates"])]
    vertex_geolayer = geoformat.feature_list_to_geolayer(feature_list=feature_list, geolayer_name="vertex_geolayer")


    grid_index = create_grid_index(geolayer=vertex_geolayer, mesh_size=1)
    grid_geolayer = geoformat.grid_index_to_geolayer(grid_index=grid_index)
    geometry_geolayer = geoformat.feature_list_to_geolayer([{"geometry": geometry}], geolayer_name="bar")

    geolayer_unioned = geoformat.union_geolayer(geolayer_list=[geometry_geolayer, grid_geolayer], geolayer_name="baz")
    geoformat.draw_geolayer(geolayer_unioned, graticule=True, show_vertices=True)
    # geoformat.draw_geometry(POLYGON, graticule=True, show_vertices=True)
    # 1 = 1 g_id
    # 0.1 = 1  g_id
    # 0.01 = 4 g_id