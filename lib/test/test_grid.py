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
            "{g_id_missing} is/are missing".format(g_id_missing=g_id_missing)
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

    # for i_param in point_to_g_id_parameters:
    #     parameters = point_to_g_id_parameters[i_param]
    #     print(test_point_to_g_id(parameters))

    geolayer = geoformat.ogr_layer_to_geolayer('data/test.geojson')
    print(geolayer)
    # geolayer_width = {'metadata': {'fields': {'ogc_fid': {'type': 0, 'width': 0, 'precision': 0, 'index': 0}, 'id': {'type': 4, 'width': 0, 'precision': 0, 'index': 1}, 'route_id': {'type': 4, 'width': 0, 'precision': 0, 'index': 2}, 'route_short_name': {'type': 4, 'width': 0, 'precision': 0, 'index': 3}, 'id_seg': {'type': 4, 'width': 0, 'precision': 0, 'index': 4}, 'id_line': {'type': 4, 'width': 0, 'precision': 0, 'index': 5}, 'id_line_topo': {'type': 4, 'width': 0, 'precision': 0, 'index': 6}, 'length': {'type': 2, 'width': 0, 'precision': 0, 'index': 7}, 'nb_coordinates': {'type': 2, 'width': 0, 'precision': 0, 'index': 8}, 'centroid_x': {'type': 2, 'width': 0, 'precision': 0, 'index': 9}, 'centroid_y': {'type': 2, 'width': 0, 'precision': 0, 'index': 10}}, 'geometry_ref': {'type': 'LineString', 'crs': 'PROJCS["WGS 84 / Pseudo-Mercator",GEOGCS["WGS 84",DATUM["WGS_1984",SPHEROID["WGS 84",6378137,298.257223563,AUTHORITY["EPSG","7030"]],AUTHORITY["EPSG","6326"]],PRIMEM["Greenwich",0,AUTHORITY["EPSG","8901"]],UNIT["degree",0.0174532925199433,AUTHORITY["EPSG","9122"]],AUTHORITY["EPSG","4326"]],PROJECTION["Mercator_1SP"],PARAMETER["central_meridian",0],PARAMETER["scale_factor",1],PARAMETER["false_easting",0],PARAMETER["false_northing",0],UNIT["metre",1,AUTHORITY["EPSG","9001"]],AXIS["X",EAST],AXIS["Y",NORTH],EXTENSION["PROJ4","+proj=merc +a=6378137 +b=6378137 +lat_ts=0.0 +lon_0=0.0 +x_0=0.0 +y_0=0 +k=1.0 +units=m +nadgrids=@null +wktext +no_defs"],AUTHORITY["EPSG","3857"]]', 'extent': (167952.16853944218, 5388680.860679348, 167972.2060477877, 5388818.984447511)}, 'name': 'test_grid'}, 'features': {0: {'geometry': {'type': 'LineString', 'bbox': (167952.16853944218, 5388680.860679348, 167972.2060477877, 5388818.984447511), 'coordinates': [[167952.16853944218, 5388680.860679348], [167972.2060477877, 5388818.984447511]]}, 'attributes': {'ogc_fid': 5, 'id': '11821949021891678:1:12', 'route_id': '11821949021891678', 'route_short_name': '202', 'id_seg': '11821949021891678:1:12', 'id_line': '11821949021891678:1:12', 'id_line_topo': '11821949021891678:1:12:1', 'length': 139.5696137138, 'nb_coordinates': 2.0, 'centroid_x': 167962.187293615, 'centroid_y': 5388749.92256343}}}}
    geolayer_height = {'metadata': {'fields': {'ogc_fid': {'type': 0, 'width': 0, 'precision': 0, 'index': 0}, 'id': {'type': 4, 'width': 0, 'precision': 0, 'index': 1}, 'route_id': {'type': 4, 'width': 0, 'precision': 0, 'index': 2}, 'route_short_name': {'type': 4, 'width': 0, 'precision': 0, 'index': 3}, 'id_seg': {'type': 4, 'width': 0, 'precision': 0, 'index': 4}, 'id_line': {'type': 4, 'width': 0, 'precision': 0, 'index': 5}, 'id_line_topo': {'type': 4, 'width': 0, 'precision': 0, 'index': 6}, 'length': {'type': 2, 'width': 0, 'precision': 0, 'index': 7}, 'nb_coordinates': {'type': 2, 'width': 0, 'precision': 0, 'index': 8}, 'centroid_x': {'type': 2, 'width': 0, 'precision': 0, 'index': 9}, 'centroid_y': {'type': 2, 'width': 0, 'precision': 0, 'index': 10}, 'id_line_topo_seg': {'type': 4, 'width': 0, 'precision': 0, 'index': 11}}, 'geometry_ref': {'type': 'LineString', 'crs': 'PROJCS["WGS 84 / Pseudo-Mercator",GEOGCS["WGS 84",DATUM["WGS_1984",SPHEROID["WGS 84",6378137,298.257223563,AUTHORITY["EPSG","7030"]],AUTHORITY["EPSG","6326"]],PRIMEM["Greenwich",0,AUTHORITY["EPSG","8901"]],UNIT["degree",0.0174532925199433,AUTHORITY["EPSG","9122"]],AUTHORITY["EPSG","4326"]],PROJECTION["Mercator_1SP"],PARAMETER["central_meridian",0],PARAMETER["scale_factor",1],PARAMETER["false_easting",0],PARAMETER["false_northing",0],UNIT["metre",1,AUTHORITY["EPSG","9001"]],AXIS["X",EAST],AXIS["Y",NORTH],EXTENSION["PROJ4","+proj=merc +a=6378137 +b=6378137 +lat_ts=0.0 +lon_0=0.0 +x_0=0.0 +y_0=0 +k=1.0 +units=m +nadgrids=@null +wktext +no_defs"],AUTHORITY["EPSG","3857"]]', 'extent': (168148.09084323974, 5387529.909342526, 169325.85105583287, 5388941.762858973)}, 'name': 'test'}, 'features': {0: {'geometry': {'type': 'LineString', 'bbox': (168148.09084323974, 5387529.909342526, 169325.85105583287, 5388941.762858973), 'coordinates': [[168148.09084323974, 5388941.762858973], [169325.85105583287, 5387529.909342526]]}, 'attributes': {'ogc_fid': 8, 'id': '11821949021891678:1:15', 'route_id': '11821949021891678', 'route_short_name': '202', 'id_seg': '11821949021891678:1:15', 'id_line': '11821949021891678:1:15', 'id_line_topo': '11821949021891678:1:15:1', 'length': 1838.5998668197, 'nb_coordinates': 2.0, 'centroid_x': 168736.9709495363, 'centroid_y': 5388235.83610075, 'id_line_topo_seg': '11821949021891678:1:15:1:0'}}}}

    ## connexion parameters
    host = 'db-prod-tc-001.mappy.priv'
    database = 'tcdev'
    user = 'tc'
    pwd = 'tc1234'
    port = 5432
    schema = 'toulouse_fc38e207207d1bc90bb0252f68240923'
    working_schema = 'working_schema_2'
    pg = "PG: host={} dbname={} user={} password={} port={} schemas={}"
    pg_working_schema = pg.format(host,
                                  database,
                                  user,
                                  pwd,
                                  port,
                                  working_schema)
    ogr_options = ['GEOMETRY_NAME=geom', 'OVERWRITE=YES']

    mesh_size = 30
    geolayer['metadata']['geometry_ref']['crs'] = 3857
    grid_index = geoformat.create_grid_index(geolayer_height, mesh_size)
    grid_to_geolayer = geoformat.grid_index_to_geolayer(grid_index)
    print(geolayer['metadata']['name'])
    print(grid_to_geolayer['metadata']['name'])
    geoformat.geolayer_to_ogr_layer(geolayer, pg_working_schema, 'postgresql', ogr_options)
    geoformat.geolayer_to_ogr_layer(grid_to_geolayer, pg_working_schema, 'postgresql', ogr_options)

    # point = (167952.16853944218, 5388680.860679348)
    # for g_id in geoformat.point_to_g_id(point, mesh_size=mesh_size):
    #     print(g_id)

    # print(test_create_grid_index(geolayer))
