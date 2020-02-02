import geoformat

point_to_g_id_parameters = {
    0: {
        "point": (168158.34003543295, 5388929.476522685),
        "mesh_size": 30,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(5605, 179630)},
    },
    1: {
        "point": (10, 10),
        "mesh_size": 10,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(0, 1), (1, 0), (0, 0), (1, 1)},
    },
    2: {
        "point": (0, 0),
        "mesh_size": 10,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(0, 0), (-1, 0), (-1, -1), (0, -1)},
    },
    3: {
        "point": (0, 10),
        "mesh_size": 10,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(0, 0), (0, 1), (-1, 1), (-1, 0)},
    },
    4: {
        "point": (10, 0),
        "mesh_size": 10,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(0, 0), (1, 0), (0, -1), (1, -1)},
    },
    5: {
        "point": (5, 10),
        "mesh_size": 10,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(0, 0), (0, 1)},
    },
    6: {
        "point": (5, 0),
        "mesh_size": 10,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(0, 0), (0, -1)},
    },
    7: {
        "point": (0, 5),
        "mesh_size": 10,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(0, 0), (-1, 0)},
    },
    8: {
        "point": (10, 5),
        "mesh_size": 10,
        "x_grid_origin": 0,
        "y_grid_origin": 0,
        "return_values_set": {(0, 0), (1, 0)},
    },
    9: {
        "point": (5, 5),
        "mesh_size": 10,
        "x_grid_origin": 5,
        "y_grid_origin": 5,
        "return_values_set": {(0, 0), (0, -1), (-1, -1), (-1, 0)},
    },
}


def test_point_to_g_id(parameters):
    """
    Testing function geoformat.point_to_gid()
    :return:
    """
    point = parameters["point"]
    mesh_size = parameters["mesh_size"]
    return_values_set = parameters["return_values_set"]
    x_grid_origin = parameters["x_grid_origin"]
    y_grid_origin = parameters["y_grid_origin"]
    g_id_set = set()
    for g_id in geoformat.point_to_g_id(
        point=point,
        mesh_size=mesh_size,
        x_grid_origin=x_grid_origin,
        y_grid_origin=y_grid_origin,
    ):
        g_id_set.update([g_id])

    if g_id_set == return_values_set:
        g_id_value = True
    else:
        g_id_value = False

    if g_id_value is True:
        return True
    else:
        g_id_missing = return_values_set.difference(g_id_set)
        g_id_missing = str(g_id_missing)
        raise ValueError(
            "{g_id_missing) is/are missing".format(g_id_missing=g_id_missing)
        )


def test_create_grid_index(geolayer):

    # grid_idx = geoformat.create_grid_index(geolayer, x_grid_origin=8, y_grid_origin=10)
    grid_idx = geoformat.create_grid_index(geolayer, x_grid_origin=0, y_grid_origin=0)
    geolayer = geoformat.grid_index_to_geolayer(grid_idx)
    geoformat.geolayer_to_ogr_layer(geolayer, "data/geojson/", "geojson")
    print(grid_idx["metadata"])
    print(len(grid_idx["index"]))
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

    for i_param in point_to_g_id_parameters:
        parameters = point_to_g_id_parameters[i_param]
        print(test_point_to_g_id(parameters))

    # print(test_create_grid_index(geolayer))
