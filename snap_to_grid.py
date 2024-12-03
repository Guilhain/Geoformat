import geoformat
from geoformat.conversion.bbox_conversion import bbox_to_polygon_coordinates
from geoformat.index.geometry.grid import (
    bbox_to_g_id,
    g_id_to_bbox
)

from geoformat.conversion.geometry_conversion import geometry_to_bbox
from geoformat.geoprocessing.geoparameters.bbox import expand_bbox

def snap_vertex(vertex, size_x, size_y, origin_x, origin_y, snap_position):
    """"""
    ...


def create_grid(bbox, x_mesh_size, y_mesh_size, x_grid_origin, y_grid_origin):
    ...

if __name__ == '__main__':

    bbox = (215246.6716210954, 6222585.597773438, 234814.5508593768, 6242153.477011718)
    vertex_in_bbox_a = (219976.0, 6239467.0)
    vertex_in_bbox_b = (215257.8, 6229272.2)
    vertex_in_bbox_c = (221380.44636, 6229632.28694)
    tile_polygon = {"type": "Polygon", "coordinates": bbox_to_polygon_coordinates(bbox)}
    point_a = {"type": "Point", "coordinates": vertex_in_bbox_a}
    point_b = {"type": "Point", "coordinates": vertex_in_bbox_b}
    point_c = {"type": "Point", "coordinates": vertex_in_bbox_c}
    res = 4096
    x_length, y_length = abs(bbox[0] - bbox[2]), abs(bbox[3] - bbox[1])
    x_length_in_res_size = x_length / res
    y_length_in_res_size = y_length / res
    point_list = [point_a, point_b, point_c]
    geometries = [tile_polygon]
    for geometry in point_list:
        geometry_bbox = geometry_to_bbox(geometry=geometry)
        geometry_bbox_expand_res = expand_bbox(bbox=geometry_bbox, expand_value=x_length_in_res_size)
        for g_id in bbox_to_g_id(bbox=geometry_bbox_expand_res, mesh_size=x_length_in_res_size, x_grid_origin=bbox[0], y_grid_origin=bbox[1]):
            polygon_bbox = g_id_to_bbox(g_id=g_id, mesh_size_x=x_length_in_res_size, x_grid_origin=bbox[0],
                                        y_grid_origin=bbox[1])
            polygon_coordinates = bbox_to_polygon_coordinates(bbox=polygon_bbox)
            polygon_geometry = {"type": "Polygon", "coordinates": polygon_coordinates}
            geometries.append(polygon_geometry)


    geometries = geometries + point_list

    geometry_collection = {"type": "GeometryCollection", "geometries": geometries}

    geoformat.draw_geometry(geometry=geometry_collection)

    """
    Creation d'un objet grid
    TODO -> g_id_to_bbox (adapter test à l'ajout du parametre mesh_size_y)
    
    objectif : 
        COMPARAISON : TILER VS vector_TILE BASE
        - afficher les points en 3857
        - afficher la grille de 4096 autours de ces points
        - transformer en coordonnée locales puis revenir en 3857
        - comparer le positionnement entre les deux.
        
        COMPARAISON AVEC ST_SnapToGrid()
        
        COMPARAISON AVEC ST_
        
        
    """

