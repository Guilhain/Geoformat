import geoformat


def test_point_to_g_id():
    """
    refacto test avec valeur attendu en paramètre du test + test avec x_origin grid et y origin grid
    :return:
    """
    point = (168158.34003543295, 5388929.476522685)
    mesh_size = 30
    g_id_list = []
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_list.append(g_id)

    if len(g_id_list) == 1:
        g_id_list_value = True
    else:
        g_id_list_value = False

    if g_id_list[0] == (5605, 179630):
        g_id_value = True
    else:
        g_id_value = False

    # testing points at frontier to g_id with mesh_size = 10
    # NE to g_id bbox
    mesh_size = 10
    point = (10, 10)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 1), (1, 0), (0, 0), (1, 1)}:
        g_id_set_NE_value = True
    else:
        g_id_set_NE_value = False

    # SW to g_id bbox
    point = (0, 0)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 0), (-1, 0), (-1, -1), (0, -1)}:
        g_id_set_SW_value = True
    else:
        g_id_set_SW_value = False

    # NW to g_id_bbox
    point = (0, 10)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 0), (0, 1), (-1, 1), (-1, 0)}:
        g_id_set_NW_value = True
    else:
        g_id_set_NW_value = False

    # SE to g_id_bbox
    point = (10, 0)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 0), (1, 0), (0, -1), (1, -1)}:
        g_id_set_SE_value = True
    else:
        g_id_set_SE_value = False

    # N  to g_id_bbox
    point = (5, 10)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 0), (0, 1)}:
        g_id_set_N_value = True
    else:
        g_id_set_N_value = False

    # S  to g_id_bbox
    point = (5, 0)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 0), (0, -1)}:
        g_id_set_S_value = True
    else:
        g_id_set_S_value = False

    # E to g_id_bbox
    point = (0, 5)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 0), (-1, 0)}:
        g_id_set_E_value = True
    else:
        g_id_set_E_value = False

    # W to g_id_bbox
    point = (10, 5)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 0), (1, 0)}:
        g_id_set_W_value = True
    else:
        g_id_set_W_value = False

    # x_grid_origin 5 / y_grid_origin 5
    point = (5, 5)
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(point, mesh_size, x_grid_origin=5, y_grid_origin=5):
        g_id_set.update(set([g_id]))

    if g_id_set == {(0, 0), (0, -1), (-1, -1), (-1, 0)}:
        g_id_set_xy_grid_origin_value = True
    else:
        g_id_set_xy_grid_origin_value = False


    if (
        g_id_list_value
        and g_id_value
        and g_id_set_NE_value
        and g_id_set_SW_value
        and g_id_set_NW_value
        and g_id_set_SE_value
        and g_id_set_N_value
        and g_id_set_S_value
        and g_id_set_E_value
        and g_id_set_W_value
        and g_id_set_xy_grid_origin_value
    ):
        return True
    else:
        return False


def test_create_grid_index(geolayer):

    # grid_idx = geoformat.create_grid_index(geolayer, x_grid_origin=8, y_grid_origin=10)
    grid_idx = geoformat.create_grid_index(geolayer, x_grid_origin=0, y_grid_origin=0)
    geolayer = geoformat.grid_index_to_geolayer(grid_idx)
    geoformat.geolayer_to_ogr_layer(geolayer, 'data/geojson/', 'geojson')
    print(grid_idx["metadata"])
    print(len(grid_idx['index']))
    if "metadata" in grid_idx:
        if "type" in grid_idx["metadata"]:
            if grid_idx["metadata"]["type"] == "grid":
                grid_value = True
            else:
                raise ValueError
        else:
            raise KeyError("'type' key is missing in grid index")

        if "mesh_size" in grid_idx["metadata"]:
            if round(grid_idx["metadata"]["mesh_size"], 2) == 15.09:
                mesh_size_value = True
            else:
                raise ValueError
        else:
            raise KeyError("'mesh_size' key is missing in grid index")

        if "x_grid_origin" in grid_idx["metadata"]:
            if grid_idx["metadata"]["x_grid_origin"] == 8:
                x_origin_value = True
            else:
                raise ValueError
        else:
            raise KeyError("'x_grid_origin' key is missing in grid index")

        if "y_grid_origin" in grid_idx["metadata"]:
            if grid_idx["metadata"]["y_grid_origin"] == 10:
                y_origin_value = True
            else:
                raise ValueError
        else:
            raise KeyError("'y_grid_origin' key is missing in grid index")

    else:
        raise KeyError("'metadata' key is missing in grid index")

    if "index" in grid_idx:
        print(grid_idx["index"])
        if len(grid_idx["index"]) == 9:
            nb_index_value = True
        else:
            nb_index_value = False
    else:
        raise KeyError("'index' key is missing in grid index")

    grid_geolayer = geoformat.grid_index_to_geolayer(grid_idx)
    if grid_geolayer:
        grid_geolayer_value = True
    else:
        grid_geolayer_value = False

    if (
        grid_value
        and mesh_size_value
        and x_origin_value
        and y_origin_value
        and nb_index_value
        and grid_geolayer_value
    ):
        return True
    else:
        return False


if __name__ == "__main__":
    geolayer = {
        "metadata": {
            "geometry_ref": {"type": "Polygon"},
            "name": "Feature_MultiPolygon_2",
        },
        "features": {
            0: {
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [
                        (
                            (3.78, 10.0),
                            (-14.0, 1.52),
                            (3.78, 6.5),
                            (8.0, 3.0),
                            (3.78, 10.0),
                        )
                    ],
                }
            },
            1: {
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [
                        ((3.0, 3.0), (8.0, -2.0), (-3.0, -3.0), (3.0, 3.0))
                    ],
                }
            },
            2: {
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [
                        ((-13.28, -5.0), (-9.0, -2.2), (-1.0, -8.0), (-13.28, -5.0))
                    ],
                }
            },
        },
    }

    print(test_point_to_g_id())
    # print(test_create_grid_index(geolayer))



#geolayer = geoformat.ogr_layer_to_geolayer("data/geojson/Feature_MultiPolygon_2.geojson")
grid = geoformat.create_grid_index(geolayer, x_grid_origin=8, y_grid_origin=10)
grid_geolayer = geoformat.grid_index_to_geolayer(grid)
geoformat.geolayer_to_ogr_layer(grid_geolayer, 'data/geojson/', 'geojson')