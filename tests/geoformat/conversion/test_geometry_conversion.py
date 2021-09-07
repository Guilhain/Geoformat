from geoformat.conversion.geometry_conversion import (
    geometry_type_to_2d_geometry_type,
    geometry_to_2d_geometry,
    geometry_to_geometry_collection,
    single_geometry_to_multi_geometry,
    multi_geometry_to_single_geometry,
    geometry_to_multi_geometry,
    wkb_to_geometry,
    geometry_to_wkb,
    wkt_to_geometry,
    geometry_to_wkt,
    force_rhr,
    geometry_to_bbox,
    reproject_geometry,
    geometry_to_ogr_geometry,
    ogr_geometry_to_geometry
)

from tests.data.geometries import (
    POINT,
    POINT_EMPTY,
    MULTIPOINT,
    MULTIPOINT_EMPTY,
    LINESTRING,
    LINESTRING_EMPTY,
    MULTILINESTRING,
    MULTILINESTRING_EMPTY,
    POLYGON,
    POLYGON_EMPTY,
    MULTIPOLYGON,
    MULTIPOLYGON_EMPTY,
    GEOMETRYCOLLECTION,
    GEOMETRYCOLLECTION_EMPTY,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
    POINT_WITH_BBOX,
    MULTIPOINT_WITH_BBOX,
    LINESTRING_WITH_BBOX,
    MULTILINESTRING_WITH_BBOX,
    POLYGON_WITH_BBOX,
    MULTIPOLYGON_WITH_BBOX,
    GEOMETRYCOLLECTION_WITH_BBOX,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WITH_BBOX,
    POINT_WKB_BIG_ENDIAN,
    LINESTRING_WKB_BIG_ENDIAN,
    POLYGON_WKB_BIG_ENDIAN,
    MULTIPOINT_WKB_BIG_ENDIAN,
    MULTILINESTRING_WKB_BIG_ENDIAN,
    MULTIPOLYGON_WKB_BIG_ENDIAN,
    GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
    POINT_WKB_LITTLE_ENDIAN,
    LINESTRING_WKB_LITTLE_ENDIAN,
    POLYGON_WKB_LITTLE_ENDIAN,
    MULTIPOINT_WKB_LITTLE_ENDIAN,
    MULTILINESTRING_WKB_LITTLE_ENDIAN,
    MULTIPOLYGON_WKB_LITTLE_ENDIAN,
    GEOMETRYCOLLECTION_WKB_LITTLE_ENDIAN,
    MULTIPOINT_WKB_VARYING_ENDIAN,
    MULTILINESTRING_WKB_VARYING_ENDIAN,
    MULTIPOLYGON_WKB_VARYING_ENDIAN,
    GEOMETRYCOLLECTION_WKB_VARYING_ENDIAN,
    POINT_EMPTY_WKB_BIG_ENDIAN,
    POINT_EMPTY_WKB_LITTLE_ENDIAN,
    LINESTRING_EMPTY_WKB_BIG_ENDIAN,
    LINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
    POLYGON_EMPTY_WKB_BIG_ENDIAN,
    POLYGON_EMPTY_WKB_LITTLE_ENDIAN,
    MULTIPOINT_EMPTY_WKB_BIG_ENDIAN,
    MULTIPOINT_EMPTY_WKB_LITTLE_ENDIAN,
    MULTILINESTRING_EMPTY_WKB_BIG_ENDIAN,
    MULTILINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
    MULTIPOLYGON_EMPTY_WKB_BIG_ENDIAN,
    MULTIPOLYGON_EMPTY_WKB_LITTLE_ENDIAN,
    GEOMETRYCOLLECTION_EMPTY_WKB_BIG_ENDIAN,
    GEOMETRYCOLLECTION_EMPTY_WKB_LITTLE_ENDIAN,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_BIG_ENDIAN,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_LITTLE_ENDIAN,
    POINT_WKT,
    POINT_EMPTY_WKT,
    LINESTRING_WKT,
    LINESTRING_EMPTY_WKT,
    POLYGON_WKT,
    POLYGON_EMPTY_WKT,
    MULTIPOINT_WKT,
    MULTIPOINT_EMPTY_WKT,
    MULTILINESTRING_WKT,
    MULTILINESTRING_EMPTY_WKT,
    MULTIPOLYGON_WKT,
    MULTIPOLYGON_EMPTY_WKT,
    GEOMETRYCOLLECTION_WKT,
    GEOMETRYCOLLECTION_EMPTY_WKT,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT,
    POINT_3D,
    LINESTRING_3D,
    POLYGON_3D,
    MULTIPOINT_3D,
    MULTILINESTRING_3D,
    MULTIPOLYGON_3D,
    GEOMETRYCOLLECTION_3D,
    POINT_paris,
    LINESTRING_loire,
    POLYGON_france,
    MULTIPOINT_paris_tokyo,
    MULTILINESTRING_loire_katsuragawa_river,
    MULTIPOLYGON_france_japan,
    GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan
)

from test_all import (
    test_function,
    test_dependencies
)

try:
    from osgeo import ogr
except ImportError:
    pass


geometry_type_to_2d_geometry_type_parameters = {
    0: {
        "geometry_type": "POINT",
        "return_value": "Point"
    },
    1: {
        "geometry_type": "Linestring",
        "return_value": "LineString"
    },
    2: {
        "geometry_type": "Polygon",
        "return_value": "Polygon"
    },
    3: {
        "geometry_type": "multipoint",
        "return_value": "MultiPoint"
    },
    4: {
        "geometry_type": "MultiLInestring",
        "return_value": "MultiLineString"
    },
    5: {
        "geometry_type": "MultiPolygon",
        "return_value": "MultiPolygon"
    },
    6: {
        "geometry_type": "MultiPolygon",
        "return_value": "MultiPolygon"
    },
    7: {
        "geometry_type": "GEOMETRYCOLLECTION",
        "return_value": "GeometryCollection"
    },
    8: {
        "geometry_type": "Point25D",
        "return_value": "Point"
    },
    9: {
        "geometry_type": "LineString25D",
        "return_value": "LineString"
    },
    10: {
        "geometry_type": "Polygon25D",
        "return_value": "Polygon"
    },
    11: {
        "geometry_type": "MultiPoint25D",
        "return_value": "MultiPoint"
    },
    12: {
        "geometry_type": "MultiLineString25D",
        "return_value": "MultiLineString"
    },
    13: {
        "geometry_type": "MultiPolygon25D",
        "return_value": "MultiPolygon"
    },
}

geometry_to_2d_geometry_parameters = {
    0: {
        "geometry": POINT_3D,
        "bbox": False,
        "return_value": POINT
    },
    1: {
        "geometry": LINESTRING_3D,
        "bbox": False,
        "return_value": LINESTRING
    },
    2: {
        "geometry": POLYGON_3D,
        "bbox": False,
        "return_value": POLYGON
    },
    3: {
        "geometry": MULTIPOINT_3D,
        "bbox": False,
        "return_value": MULTIPOINT
    },
    4: {
        "geometry": MULTILINESTRING_3D,
        "bbox": False,
        "return_value": MULTILINESTRING
    },
    5: {
        "geometry": MULTIPOLYGON_3D,
        "bbox": False,
        "return_value": MULTIPOLYGON
    },
    6: {
        "geometry": GEOMETRYCOLLECTION_3D,
        "bbox": False,
        "return_value": GEOMETRYCOLLECTION
    }
}

geometry_to_geometry_collection_parameters = {
    0: {
        "geometry": POINT,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [POINT_WITH_BBOX], "bbox": POINT_WITH_BBOX['bbox']}
    },
    1: {
        "geometry": LINESTRING,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [LINESTRING_WITH_BBOX], "bbox": LINESTRING_WITH_BBOX['bbox']}
    },
    2: {
        "geometry": POLYGON,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [POLYGON_WITH_BBOX], "bbox": POLYGON_WITH_BBOX['bbox']}
    },
    3: {
        "geometry": MULTIPOINT,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [MULTIPOINT_WITH_BBOX], "bbox": MULTIPOINT_WITH_BBOX['bbox']}
    },
    4: {
        "geometry": MULTILINESTRING,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [MULTILINESTRING_WITH_BBOX], "bbox": MULTILINESTRING_WITH_BBOX['bbox']}
    },
    5: {
        "geometry": MULTIPOLYGON,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [MULTIPOLYGON_WITH_BBOX], "bbox": MULTIPOLYGON_WITH_BBOX['bbox']}
    },
    6: {
        "geometry": GEOMETRYCOLLECTION,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": GEOMETRYCOLLECTION_WITH_BBOX
    },
    7: {
        "geometry": POINT_EMPTY,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [POINT_EMPTY]}
    },
    8: {
        "geometry": LINESTRING_EMPTY,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [LINESTRING_EMPTY]}
    },
    9: {
        "geometry": POLYGON_EMPTY,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [POLYGON_EMPTY]}
    },
    10: {
        "geometry": MULTIPOINT_EMPTY,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [MULTIPOINT_EMPTY]}
    },
    11: {
        "geometry": MULTILINESTRING_EMPTY,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [MULTILINESTRING_EMPTY]}
    },
    12: {
        "geometry": MULTIPOLYGON_EMPTY,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {"type": "GeometryCollection", "geometries": [MULTIPOLYGON_EMPTY]}
    },
    13: {
        "geometry": GEOMETRYCOLLECTION_EMPTY,
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": GEOMETRYCOLLECTION_EMPTY
    },
    14: {
        "geometry": {'type': 'GeometryCollection', 'geometries': [{'type': 'Polygon', 'coordinates': []}]},
        "geometry_type_filter": None,
        "bbox": True,
        "return_value": {'type': 'GeometryCollection', 'geometries': [{'type': 'Polygon', 'coordinates': []}]}
    },
    15: {
        "geometry": GEOMETRYCOLLECTION,
        "geometry_type_filter": None,
        "bbox": False,
        "return_value": GEOMETRYCOLLECTION
    }
}

geometry_to_multi_geometry_parameters = {
    0: {"geometry": POINT,
        "bbox": False,
        "return_value": {'type': "MultiPoint", "coordinates": [POINT['coordinates']]}
    },
    1: {"geometry": LINESTRING,
        "bbox": False,
        "return_value": {"type": "MultiLineString", "coordinates": [LINESTRING['coordinates']]}
    },
    2: {"geometry": POLYGON,
        "bbox": False,
        "return_value":  {"type": "MultiPolygon", "coordinates": [POLYGON['coordinates']]}
    },
    3: {
        "geometry": MULTIPOINT,
        "bbox": False,
        "return_value": MULTIPOINT
    },
    4: {
        "geometry": MULTILINESTRING,
        "bbox": False,
        "return_value": MULTILINESTRING
    },
    5: {
        "geometry": MULTIPOLYGON,
        "bbox": False,
        "return_value": MULTIPOLYGON
    },
    6: {
        "geometry": GEOMETRYCOLLECTION,
        "bbox": False,
        "return_value": {"type": "GeometryCollection", "geometries": [
            {"type": "MultiPoint", "coordinates": [[-115.81, 37.24]]},
            {"type": "MultiLineString", "coordinates": [[[8.919, 44.4074], [8.923, 44.4075]]]},
            {"type": "MultiPolygon", "coordinates": [[[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]]},
            {"type": "MultiPoint", "coordinates": [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]},
            {"type": "MultiLineString", "coordinates": [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]},
            {"type": "MultiPolygon", "coordinates": [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]}
        ]
        }
    },
    7: {"geometry": POINT,
        "bbox": True,
        "return_value": {'type': "MultiPoint", "coordinates": [POINT_WITH_BBOX['coordinates']], "bbox": POINT_WITH_BBOX["bbox"]}
        },
    8: {"geometry": LINESTRING,
        "bbox": True,
        "return_value": {"type": "MultiLineString", "coordinates": [LINESTRING_WITH_BBOX['coordinates']], "bbox": LINESTRING_WITH_BBOX["bbox"]}
        },
    9: {"geometry": POLYGON,
        "bbox": True,
        "return_value": {"type": "MultiPolygon", "coordinates": [POLYGON_WITH_BBOX['coordinates']], "bbox": POLYGON_WITH_BBOX["bbox"]}
        },
    10: {
        "geometry": MULTIPOINT,
        "bbox": True,
        "return_value": MULTIPOINT_WITH_BBOX
    },
    11: {
        "geometry": MULTILINESTRING,
        "bbox": True,
        "return_value": MULTILINESTRING_WITH_BBOX
    },
    12: {
        "geometry": MULTIPOLYGON,
        "bbox": True,
        "return_value": MULTIPOLYGON_WITH_BBOX
    },
    13: {
        "geometry": GEOMETRYCOLLECTION,
        "bbox": True,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                            {'type': 'MultiPoint', 'coordinates': [[-115.81, 37.24]], 'bbox': (-115.81, 37.24, -115.81, 37.24)},
                            {'type': 'MultiLineString', 'coordinates': [[[8.919, 44.4074], [8.923, 44.4075]]], 'bbox': (8.919, 44.4074, 8.923, 44.4075)},
                            {'type': 'MultiPolygon', 'coordinates': [[[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]], 'bbox': (-120.43, -20.28, 23.194, 57.322)},
                            {'type': 'MultiPoint', 'coordinates': [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]], 'bbox': (-157.97, 19.61, -155.52, 21.46)},
                            {'type': 'MultiLineString', 'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]], 'bbox': (-130.95, -34.25, 23.15, 77.95)},
                            {'type': 'MultiPolygon', 'coordinates': [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]], 'bbox': (-130.91, -34.29, 35.12, 77.91)}
                        ],
                        'bbox': (-157.97, -34.29, 35.12, 77.95)}
    },
}

single_geometry_to_multi_geometry_parameters = {
    0: {
        "geometry": POINT,
        "bbox": False,
        "return_value": {"type": "MultiPoint", "coordinates": [POINT["coordinates"]]}
    },
    1: {
        "geometry": LINESTRING,
        "bbox": False,
        "return_value": {"type": "MultiLineString", "coordinates": [LINESTRING["coordinates"]]}
    },
    2: {
        "geometry": POLYGON,
        "bbox": False,
        "return_value": {"type": "MultiPolygon", "coordinates": [POLYGON["coordinates"]]}
    },
    3: {
        "geometry": GEOMETRYCOLLECTION,
        "bbox": False,
        "return_value": {"type": "GeometryCollection", "geometries": [{"type": "MultiPoint", "coordinates": [[-115.81, 37.24]]}, {"type": "MultiLineString", "coordinates": [[[8.919, 44.4074], [8.923, 44.4075]]]}, {"type": "MultiPolygon", "coordinates": [[[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]]}, {"type": "MultiPoint", "coordinates": [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]}, {"type": "MultiLineString", "coordinates": [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]}, {"type": "MultiPolygon", "coordinates": [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]}]}
    },
    4: {
        "geometry": POINT,
        "bbox": True,
        "return_value": {"type": "MultiPoint", "coordinates": [POINT["coordinates"]], "bbox": POINT_WITH_BBOX['bbox']}
    },
    5: {
        "geometry": LINESTRING,
        "bbox": True,
        "return_value": {"type": "MultiLineString", "coordinates": [LINESTRING["coordinates"]], "bbox": LINESTRING_WITH_BBOX['bbox']}
    },
    6: {
        "geometry": POLYGON,
        "bbox": True,
        "return_value": {"type": "MultiPolygon", "coordinates": [POLYGON["coordinates"]], "bbox": POLYGON_WITH_BBOX['bbox']}
    },
    7: {
        "geometry": GEOMETRYCOLLECTION,
        "bbox": True,
        "return_value": {
            "type": "GeometryCollection",
            "geometries": [
                {
                    "type": "MultiPoint",
                    "coordinates": [[-115.81, 37.24]],
                    "bbox": GEOMETRYCOLLECTION_WITH_BBOX['geometries'][0]['bbox']
                },
                {
                    "type": "MultiLineString",
                    "coordinates": [[[8.919, 44.4074], [8.923, 44.4075]]],
                    "bbox": GEOMETRYCOLLECTION_WITH_BBOX['geometries'][1]['bbox']
                },
                {
                    "type": "MultiPolygon",
                    "coordinates": [[[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]],
                    "bbox": GEOMETRYCOLLECTION_WITH_BBOX['geometries'][2]['bbox']
                },
                {
                    "type": "MultiPoint",
                    "coordinates": [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]],
                    "bbox": GEOMETRYCOLLECTION_WITH_BBOX['geometries'][3]['bbox']
                },
                {
                    "type": "MultiLineString",
                    "coordinates": [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]],
                    "bbox": GEOMETRYCOLLECTION_WITH_BBOX['geometries'][4]['bbox']
                },
                {
                    "type": "MultiPolygon",
                    "coordinates": [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]],
                    "bbox": GEOMETRYCOLLECTION_WITH_BBOX['geometries'][5]['bbox']
                }
            ],
        "bbox": GEOMETRYCOLLECTION_WITH_BBOX['bbox']
        }
    },
}

multi_geometry_to_single_geometry_parameters = {
    0: {"geometry": POINT,
        "bbox": False,
        "return_value": (POINT,)},
    1: {"geometry": LINESTRING,
        "bbox": False,
        "return_value": (LINESTRING,)},
    2: {"geometry": POLYGON,
        "bbox": False,
        "return_value": (POLYGON,)},
    3: {
        "geometry": MULTIPOINT,
        "bbox": False,
        "return_value": (
            {"type": "Point", "coordinates": [-155.52, 19.61]},
            {"type": "Point", "coordinates": [-156.22, 20.74]},
            {"type": "Point", "coordinates": [-157.97, 21.46]},
        ),
    },
    4: {
        "geometry": MULTILINESTRING,
        "bbox": False,
        "return_value": (
            {"type": "LineString", "coordinates": [[3.75, 9.25], [-130.95, 1.52]]},
            {
                "type": "LineString",
                "coordinates": [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]],
            },
        ),
    },
    5: {
        "geometry": MULTIPOLYGON,
        "bbox": False,
        "return_value": (
            {
                "type": "Polygon",
                "coordinates": [
                    [[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]
                ],
            },
            {
                "type": "Polygon",
                "coordinates": [
                    [[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]
                ],
            },
        ),
    },
    6: {
        "geometry": GEOMETRYCOLLECTION,
        "bbox": False,
        "return_value": (
            {"type": "Point", "coordinates": [-115.81, 37.24]},
            {"type": "LineString", "coordinates": [[8.919, 44.4074], [8.923, 44.4075]]},
            {"type": "Polygon", "coordinates": [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]},
            {"type": "Point", "coordinates": [-155.52, 19.61]},
            {"type": "Point", "coordinates": [-156.22, 20.74]},
            {"type": "Point", "coordinates": [-157.97, 21.46]},
            {"type": "LineString", "coordinates": [[3.75, 9.25], [-130.95, 1.52]]},
            {"type": "LineString", "coordinates": [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]},
            {"type": "Polygon", "coordinates": [[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]]},
            {"type": "Polygon", "coordinates": [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]}
        )
    },
    7: {"geometry": POINT,
        "bbox": True,
        "return_value": (POINT_WITH_BBOX,)},
    8: {"geometry": LINESTRING,
        "bbox": True,
        "return_value": (LINESTRING_WITH_BBOX,)},
    9: {"geometry": POLYGON,
        "bbox": True,
        "return_value": (POLYGON_WITH_BBOX,)},
    10: {
        "geometry": MULTIPOINT,
        "bbox": True,
        "return_value": (
            {"type": "Point", "coordinates": [-155.52, 19.61], "bbox": (-155.52, 19.61, -155.52, 19.61)},
            {"type": "Point", "coordinates": [-156.22, 20.74], "bbox": (-156.22, 20.74, -156.22, 20.74)},
            {"type": "Point", "coordinates": [-157.97, 21.46], "bbox": (-157.97, 21.46, -157.97, 21.46)},
        ),
    },
    11: {
        "geometry": MULTILINESTRING,
        "bbox": True,
        "return_value": (
            {"type": "LineString", "coordinates": [[3.75, 9.25], [-130.95, 1.52]], "bbox": (-130.95, 1.52, 3.75, 9.25)},
            {"type": "LineString", "coordinates": [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]], "bbox": (-1.35, -34.25, 23.15, 77.95)},
        ),
    },
    12: {
        "geometry": MULTIPOLYGON,
        "bbox": True,
        "return_value": (
            {"type": "Polygon", "coordinates": [[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], "bbox": (-130.91, 1.52, 35.12, 72.234)},
            {"type": "Polygon", "coordinates": [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]], "bbox": (-1.31, -34.29, 23.18, 77.91)},
        ),
    },
    13: {
        "geometry": GEOMETRYCOLLECTION,
        "bbox": True,
        "return_value": (
            {"type": "Point", "coordinates": [-115.81, 37.24], "bbox": (-115.81, 37.24, -115.81, 37.24)},
            {"type": "LineString", "coordinates": [[8.919, 44.4074], [8.923, 44.4075]], "bbox": (8.919, 44.4074, 8.923, 44.4075)},
            {"type": "Polygon", "coordinates": [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                                                [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]],
                "bbox": (-120.43, -20.28, 23.194, 57.322)},
            {"type": "Point", "coordinates": [-155.52, 19.61], "bbox": (-155.52, 19.61, -155.52, 19.61)},
            {"type": "Point", "coordinates": [-156.22, 20.74], "bbox": (-156.22, 20.74, -156.22, 20.74)},
            {"type": "Point", "coordinates": [-157.97, 21.46], "bbox": (-157.97, 21.46, -157.97, 21.46)},
            {"type": "LineString", "coordinates": [[3.75, 9.25], [-130.95, 1.52]], "bbox": (-130.95, 1.52, 3.75, 9.25)},
            {"type": "LineString", "coordinates": [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]], "bbox": (-1.35, -34.25, 23.15, 77.95)},
            {"type": "Polygon", "coordinates": [[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], "bbox": (-130.91, 1.52, 35.12, 72.234)},
            {"type": "Polygon", "coordinates": [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]], "bbox": (-1.31, -34.29, 23.18, 77.91)}
        ),
    },
}

geometry_to_wkb_parameters = {
    0: {
        "geometry": POINT,
        "endian_big": True,
        "return_value": POINT_WKB_BIG_ENDIAN
    },
    1: {
        "geometry": LINESTRING,
        "endian_big": True,
        "return_value": LINESTRING_WKB_BIG_ENDIAN,
    },
    2: {
        "geometry": POLYGON,
        "endian_big": True,
        "return_value": POLYGON_WKB_BIG_ENDIAN,
    },
    3: {
        "geometry": MULTIPOINT,
        "endian_big": True,
        "return_value": MULTIPOINT_WKB_BIG_ENDIAN,
    },
    4: {
        "geometry": MULTILINESTRING,
        "endian_big": True,
        "return_value": MULTILINESTRING_WKB_BIG_ENDIAN,
    },
    5: {
        "geometry": MULTIPOLYGON,
        "endian_big": True,
        "return_value": MULTIPOLYGON_WKB_BIG_ENDIAN,
    },
    6: {
        "geometry": GEOMETRYCOLLECTION,
        "endian_big": True,
        "return_value": GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
    },
    7: {
        "geometry": POINT,
        "endian_big": False,
        "return_value": POINT_WKB_LITTLE_ENDIAN,
    },
    8: {
        "geometry": LINESTRING,
        "endian_big": False,
        "return_value": LINESTRING_WKB_LITTLE_ENDIAN,
    },
    9: {
        "geometry": POLYGON,
        "endian_big": False,
        "return_value": POLYGON_WKB_LITTLE_ENDIAN,
    },
    10: {
        "geometry": MULTIPOINT,
        "endian_big": False,
        "return_value": MULTIPOINT_WKB_LITTLE_ENDIAN,
    },
    11: {
        "geometry": MULTILINESTRING,
        "endian_big": False,
        "return_value": MULTILINESTRING_WKB_LITTLE_ENDIAN,
    },
    12: {
        "geometry": MULTIPOLYGON,
        "endian_big": False,
        "return_value": MULTIPOLYGON_WKB_LITTLE_ENDIAN,
    },
    13: {
        "geometry": GEOMETRYCOLLECTION,
        "endian_big": False,
        "return_value": GEOMETRYCOLLECTION_WKB_LITTLE_ENDIAN,
    },
    14: {
        "geometry": POINT_EMPTY,
        "endian_big": True,
        "return_value": POINT_EMPTY_WKB_BIG_ENDIAN,
    },
    15: {
        "geometry": LINESTRING_EMPTY,
        "endian_big": True,
        "return_value": LINESTRING_EMPTY_WKB_BIG_ENDIAN,
    },
    16: {
        "geometry": POLYGON_EMPTY,
        "endian_big": True,
        "return_value": POLYGON_EMPTY_WKB_BIG_ENDIAN,
    },
    17: {
        "geometry": MULTIPOINT_EMPTY,
        "endian_big": True,
        "return_value": MULTIPOINT_EMPTY_WKB_BIG_ENDIAN,
    },
    18: {
        "geometry": MULTILINESTRING_EMPTY,
        "endian_big": True,
        "return_value": MULTILINESTRING_EMPTY_WKB_BIG_ENDIAN,
    },
    19: {
        "geometry": MULTIPOLYGON_EMPTY,
        "endian_big": True,
        "return_value": MULTIPOLYGON_EMPTY_WKB_BIG_ENDIAN,
    },
    20: {
        "geometry": GEOMETRYCOLLECTION_EMPTY,
        "endian_big": True,
        "return_value": GEOMETRYCOLLECTION_EMPTY_WKB_BIG_ENDIAN,
    },
    21: {
        "geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
        "endian_big": True,
        "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_BIG_ENDIAN,
    },
    22: {
        "geometry": POINT_EMPTY,
        "endian_big": False,
        "return_value": POINT_EMPTY_WKB_LITTLE_ENDIAN,
    },
    23: {
        "geometry": LINESTRING_EMPTY,
        "endian_big": False,
        "return_value": LINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
    },
    24: {
        "geometry": POLYGON_EMPTY,
        "endian_big": False,
        "return_value": POLYGON_EMPTY_WKB_LITTLE_ENDIAN,
    },
    25: {
        "geometry": MULTIPOINT_EMPTY,
        "endian_big": False,
        "return_value": MULTIPOINT_EMPTY_WKB_LITTLE_ENDIAN,
    },
    26: {
        "geometry": MULTILINESTRING_EMPTY,
        "endian_big": False,
        "return_value": MULTILINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
    },
    27: {
        "geometry": MULTIPOLYGON_EMPTY,
        "endian_big": False,
        "return_value": MULTIPOLYGON_EMPTY_WKB_LITTLE_ENDIAN,
    },
    28: {
        "geometry": GEOMETRYCOLLECTION_EMPTY,
        "endian_big": False,
        "return_value": GEOMETRYCOLLECTION_EMPTY_WKB_LITTLE_ENDIAN,
    },
    29: {
        "geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
        "endian_big": False,
        "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_LITTLE_ENDIAN,
    },
}

wkb_to_geometry_parameters = {
    0: {
        "wkb_geometry": POINT_WKB_BIG_ENDIAN,
        "return_value": POINT,
        "bbox": False
    },
    1: {
        "wkb_geometry": LINESTRING_WKB_BIG_ENDIAN,
        "return_value": LINESTRING,
        "bbox": False
    },
    2: {
        "wkb_geometry": POLYGON_WKB_BIG_ENDIAN,
        "return_value": POLYGON,
        "bbox": False
    },
    3: {
        "wkb_geometry": MULTIPOINT_WKB_BIG_ENDIAN,
        "return_value": MULTIPOINT,
        "bbox": False
    },
    4: {
        "wkb_geometry": MULTILINESTRING_WKB_BIG_ENDIAN,
        "return_value": MULTILINESTRING,
        "bbox": False
    },
    5: {
        "wkb_geometry": MULTIPOLYGON_WKB_BIG_ENDIAN,
        "return_value": MULTIPOLYGON,
        "bbox": False
    },
    6: {
        "wkb_geometry": GEOMETRYCOLLECTION_WKB_LITTLE_ENDIAN,
        "return_value": GEOMETRYCOLLECTION,
        "bbox": False
    },
    7: {
        "wkb_geometry": POINT_WKB_LITTLE_ENDIAN,
        "return_value": POINT,
        "bbox": False
    },
    8: {
        "wkb_geometry": LINESTRING_WKB_LITTLE_ENDIAN,
        "return_value": LINESTRING,
        "bbox": False
    },
    9: {
        "wkb_geometry": POLYGON_WKB_LITTLE_ENDIAN,
        "return_value": POLYGON,
        "bbox": False
    },
    10: {
        "wkb_geometry": MULTIPOINT_WKB_LITTLE_ENDIAN,
        "return_value": MULTIPOINT,
        "bbox": False
    },
    11: {
        "wkb_geometry": MULTILINESTRING_WKB_LITTLE_ENDIAN,
        "return_value": MULTILINESTRING,
        "bbox": False
    },
    12: {
        "wkb_geometry": MULTIPOLYGON_WKB_LITTLE_ENDIAN,
        "return_value": MULTIPOLYGON,
        "bbox": False
    },
    13: {
        "wkb_geometry": GEOMETRYCOLLECTION_WKB_LITTLE_ENDIAN,
        "return_value": GEOMETRYCOLLECTION,
        "bbox": False
    },
    14: {
        "wkb_geometry": MULTIPOINT_WKB_VARYING_ENDIAN,
        "return_value": MULTIPOINT,
        "bbox": False
    },
    15: {
        "wkb_geometry": MULTILINESTRING_WKB_VARYING_ENDIAN,
        "return_value": MULTILINESTRING,
        "bbox": False
    },
    16: {
        "wkb_geometry": MULTIPOLYGON_WKB_VARYING_ENDIAN,
        "return_value": MULTIPOLYGON,
        "bbox": False
    },
    17: {
        "wkb_geometry": GEOMETRYCOLLECTION_WKB_VARYING_ENDIAN,
        "return_value": GEOMETRYCOLLECTION,
        "bbox": False
    },
    18: {
        "wkb_geometry": POINT_WKB_BIG_ENDIAN,
        "return_value": POINT_WITH_BBOX,
        "bbox": True
    },
    19: {
        "wkb_geometry": LINESTRING_WKB_BIG_ENDIAN,
        "return_value": LINESTRING_WITH_BBOX,
        "bbox": True
    },
    20: {
        "wkb_geometry": POLYGON_WKB_BIG_ENDIAN,
        "return_value": POLYGON_WITH_BBOX,
        "bbox": True
    },
    21: {
        "wkb_geometry": MULTIPOINT_WKB_BIG_ENDIAN,
        "return_value": MULTIPOINT_WITH_BBOX,
        "bbox": True
    },
    22: {
        "wkb_geometry": MULTILINESTRING_WKB_BIG_ENDIAN,
        "return_value": MULTILINESTRING_WITH_BBOX,
        "bbox": True
    },
    23: {
        "wkb_geometry": MULTIPOLYGON_WKB_BIG_ENDIAN,
        "return_value": MULTIPOLYGON_WITH_BBOX,
        "bbox": True
    },
    24: {
        "wkb_geometry": GEOMETRYCOLLECTION_WKB_LITTLE_ENDIAN,
        "return_value": GEOMETRYCOLLECTION_WITH_BBOX,
        "bbox": True
    },
    25: {
        "wkb_geometry": POINT_WKB_LITTLE_ENDIAN,
        "return_value": POINT_WITH_BBOX,
        "bbox": True
    },
    26: {
        "wkb_geometry": LINESTRING_WKB_LITTLE_ENDIAN,
        "return_value": LINESTRING_WITH_BBOX,
        "bbox": True
    },
    27: {
        "wkb_geometry": POLYGON_WKB_LITTLE_ENDIAN,
        "return_value": POLYGON_WITH_BBOX,
        "bbox": True
    },
    28: {
        "wkb_geometry": MULTIPOINT_WKB_LITTLE_ENDIAN,
        "return_value": MULTIPOINT_WITH_BBOX,
        "bbox": True
    },
    29: {
        "wkb_geometry": MULTILINESTRING_WKB_LITTLE_ENDIAN,
        "return_value": MULTILINESTRING_WITH_BBOX,
        "bbox": True
    },
    30: {
        "wkb_geometry": MULTIPOLYGON_WKB_LITTLE_ENDIAN,
        "return_value": MULTIPOLYGON_WITH_BBOX,
        "bbox": True
    },
    31: {
        "wkb_geometry": GEOMETRYCOLLECTION_WKB_LITTLE_ENDIAN,
        "return_value": GEOMETRYCOLLECTION_WITH_BBOX,
        "bbox": True
    },
    32: {
        "wkb_geometry": MULTIPOINT_WKB_VARYING_ENDIAN,
        "return_value": MULTIPOINT_WITH_BBOX,
        "bbox": True
    },
    33: {
        "wkb_geometry": MULTILINESTRING_WKB_VARYING_ENDIAN,
        "return_value": MULTILINESTRING_WITH_BBOX,
        "bbox": True
    },
    34: {
        "wkb_geometry": MULTIPOLYGON_WKB_VARYING_ENDIAN,
        "return_value": MULTIPOLYGON_WITH_BBOX,
        "bbox": True
    },
    35: {
        "wkb_geometry": GEOMETRYCOLLECTION_WKB_VARYING_ENDIAN,
        "return_value": GEOMETRYCOLLECTION_WITH_BBOX,
        "bbox": True
    },
    36: {
        "wkb_geometry": POINT_EMPTY_WKB_BIG_ENDIAN,
        "return_value": POINT_EMPTY,
        "bbox": True
    },
    37: {
        "wkb_geometry": POINT_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": POINT_EMPTY,
        "bbox": True
    },
    38: {
        "wkb_geometry": LINESTRING_EMPTY_WKB_BIG_ENDIAN,
        "return_value": LINESTRING_EMPTY,
        "bbox": True
    },
    39: {
        "wkb_geometry": LINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": LINESTRING_EMPTY,
        "bbox": True
    },
    40: {
        "wkb_geometry": POLYGON_EMPTY_WKB_BIG_ENDIAN,
        "return_value": POLYGON_EMPTY,
        "bbox": True
    },
    41: {
        "wkb_geometry": POLYGON_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": POLYGON_EMPTY,
        "bbox": True
    },
    42: {
        "wkb_geometry": MULTIPOINT_EMPTY_WKB_BIG_ENDIAN ,
        "return_value": MULTIPOINT_EMPTY,
        "bbox": True
    },
    43: {
        "wkb_geometry": MULTIPOINT_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": MULTIPOINT_EMPTY,
        "bbox": True
    },
    44: {
        "wkb_geometry": MULTILINESTRING_EMPTY_WKB_BIG_ENDIAN,
        "return_value": MULTILINESTRING_EMPTY,
        "bbox": True
    },
    45: {
        "wkb_geometry": MULTILINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": MULTILINESTRING_EMPTY,
        "bbox": True
    },
    46: {
        "wkb_geometry": MULTIPOLYGON_EMPTY_WKB_BIG_ENDIAN,
        "return_value": MULTIPOLYGON_EMPTY,
        "bbox": True
    },
    47: {
        "wkb_geometry": MULTIPOLYGON_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": MULTIPOLYGON_EMPTY,
        "bbox": True
    },
    48: {
        "wkb_geometry": GEOMETRYCOLLECTION_EMPTY_WKB_BIG_ENDIAN,
        "return_value": GEOMETRYCOLLECTION_EMPTY,
        "bbox": True
    },
    49: {
        "wkb_geometry": GEOMETRYCOLLECTION_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": GEOMETRYCOLLECTION_EMPTY,
        "bbox": True
    },
    50: {
        "wkb_geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_BIG_ENDIAN,
        "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WITH_BBOX,
        "bbox": True
    },
    51: {
        "wkb_geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_LITTLE_ENDIAN,
        "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WITH_BBOX,
        "bbox": True
    },
    52: {
        "wkb_geometry": POINT_EMPTY_WKB_BIG_ENDIAN,
        "return_value": POINT_EMPTY,
        "bbox": False
    },
    53: {
        "wkb_geometry": POINT_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": POINT_EMPTY,
        "bbox": False
    },
    54: {
        "wkb_geometry": LINESTRING_EMPTY_WKB_BIG_ENDIAN,
        "return_value": LINESTRING_EMPTY,
        "bbox": False
    },
    55: {
        "wkb_geometry": LINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": LINESTRING_EMPTY,
        "bbox": False
    },
    56: {
        "wkb_geometry": POLYGON_EMPTY_WKB_BIG_ENDIAN,
        "return_value": POLYGON_EMPTY,
        "bbox": False
    },
    57: {
        "wkb_geometry": POLYGON_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": POLYGON_EMPTY,
        "bbox": False
    },
    58: {
        "wkb_geometry": MULTIPOINT_EMPTY_WKB_BIG_ENDIAN ,
        "return_value": MULTIPOINT_EMPTY,
        "bbox": False
    },
    59: {
        "wkb_geometry": MULTIPOINT_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": MULTIPOINT_EMPTY,
        "bbox": False
    },
    60: {
        "wkb_geometry": MULTILINESTRING_EMPTY_WKB_BIG_ENDIAN,
        "return_value": MULTILINESTRING_EMPTY,
        "bbox": False
    },
    61: {
        "wkb_geometry": MULTILINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": MULTILINESTRING_EMPTY,
        "bbox": False
    },
    62: {
        "wkb_geometry": MULTIPOLYGON_EMPTY_WKB_BIG_ENDIAN,
        "return_value": MULTIPOLYGON_EMPTY,
        "bbox": False
    },
    63: {
        "wkb_geometry": MULTIPOLYGON_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": MULTIPOLYGON_EMPTY,
        "bbox": False
    },
    64: {
        "wkb_geometry": GEOMETRYCOLLECTION_EMPTY_WKB_BIG_ENDIAN,
        "return_value": GEOMETRYCOLLECTION_EMPTY,
        "bbox": False
    },
    65: {
        "wkb_geometry": GEOMETRYCOLLECTION_EMPTY_WKB_LITTLE_ENDIAN,
        "return_value": GEOMETRYCOLLECTION_EMPTY,
        "bbox": False
    },
    66: {
        "wkb_geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_BIG_ENDIAN,
        "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
        "bbox": False
    },
    67: {
        "wkb_geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_LITTLE_ENDIAN,
        "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
        "bbox": False
    },
}

geometry_to_wkt_parameters = {
    0: {
        "geometry": POINT,
        "return_value": POINT_WKT
    },
    1: {
        "geometry": LINESTRING,
        "return_value": LINESTRING_WKT
    },
    2: {
        "geometry": POLYGON,
        "return_value": POLYGON_WKT
    },
    3: {
        "geometry": MULTIPOINT,
        "return_value": MULTIPOINT_WKT
    },
    4: {
        "geometry": MULTILINESTRING,
        "return_value": MULTILINESTRING_WKT
    },
    5: {
        "geometry": MULTIPOLYGON,
        "return_value": MULTIPOLYGON_WKT
    },
    6: {
        "geometry": GEOMETRYCOLLECTION,
        "return_value": GEOMETRYCOLLECTION_WKT
    },
    7: {
        "geometry": POINT_EMPTY,
        "return_value": POINT_EMPTY_WKT
    },
    8: {
        "geometry": LINESTRING_EMPTY,
        "return_value": LINESTRING_EMPTY_WKT
    },
    9: {
        "geometry": POLYGON_EMPTY,
        "return_value": POLYGON_EMPTY_WKT
    },
    10: {
        "geometry": MULTIPOINT_EMPTY,
        "return_value": MULTIPOINT_EMPTY_WKT
    },
    11: {
        "geometry": MULTILINESTRING_EMPTY,
        "return_value": MULTILINESTRING_EMPTY_WKT
    },
    12: {
        "geometry": MULTIPOLYGON_EMPTY,
        "return_value": MULTIPOLYGON_EMPTY_WKT
    },
    13: {
        "geometry": GEOMETRYCOLLECTION_EMPTY,
        "return_value": GEOMETRYCOLLECTION_EMPTY_WKT
    },
    14: {
        "geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
        "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT
    }
}

wkt_to_geometry_parameters = {
    0: {
        "wkt_geometry": POINT_WKT,
        "bbox": False,
        "return_value": POINT
    },
    1: {
        "wkt_geometry": LINESTRING_WKT,
        "bbox": False,
        "return_value": LINESTRING
    },
    2: {
        "wkt_geometry": POLYGON_WKT,
        "bbox": False,
        "return_value": POLYGON
    },
    3: {
        "wkt_geometry": MULTIPOINT_WKT,
        "bbox": False,
        "return_value": MULTIPOINT
     },
    4: {
        "wkt_geometry": MULTILINESTRING_WKT,
        "bbox": False,
        "return_value": MULTILINESTRING
    },
    5: {
        "wkt_geometry": MULTIPOLYGON_WKT,
        "bbox": False,
        "return_value": MULTIPOLYGON
    },
    6: {
        "wkt_geometry": GEOMETRYCOLLECTION_WKT,
        "bbox": False,
        "return_value": GEOMETRYCOLLECTION
    },
    7: {
        "wkt_geometry": POINT_WKT,
        "bbox": True,
        "return_value": POINT_WITH_BBOX
    },
    8: {
        "wkt_geometry": LINESTRING_WKT,
        "bbox": True,
        "return_value": LINESTRING_WITH_BBOX
    },
    9: {
        "wkt_geometry": POLYGON_WKT,
        "bbox": True,
        "return_value": POLYGON_WITH_BBOX
    },
    10: {
        "wkt_geometry": MULTIPOINT_WKT,
        "bbox": True,
        "return_value": MULTIPOINT_WITH_BBOX
    },
    11: {
        "wkt_geometry": MULTILINESTRING_WKT,
        "bbox": True,
        "return_value": MULTILINESTRING_WITH_BBOX
    },
    12: {
        "wkt_geometry": MULTIPOLYGON_WKT,
        "bbox": True,
        "return_value": MULTIPOLYGON_WITH_BBOX
    },
    13: {
        "wkt_geometry": GEOMETRYCOLLECTION_WKT,
        "bbox": True,
        "return_value": GEOMETRYCOLLECTION_WITH_BBOX
    },
    14: {
        "wkt_geometry": POINT_EMPTY_WKT,
        "bbox": False,
        "return_value": POINT_EMPTY
    },
    15: {
        "wkt_geometry": LINESTRING_EMPTY_WKT,
        "bbox": False,
        "return_value": LINESTRING_EMPTY
    },
    16: {
        "wkt_geometry": POLYGON_EMPTY_WKT,
        "bbox": False,
        "return_value": POLYGON_EMPTY
    },
    17: {
        "wkt_geometry": MULTIPOINT_EMPTY_WKT,
        "bbox": False,
        "return_value": MULTIPOINT_EMPTY
    },
    18: {
        "wkt_geometry": MULTILINESTRING_EMPTY_WKT,
        "bbox": False,
        "return_value": MULTILINESTRING_EMPTY
    },
    19: {
        "wkt_geometry": MULTIPOLYGON_EMPTY_WKT,
        "bbox": False,
        "return_value": MULTIPOLYGON_EMPTY
    },
    20: {
        "wkt_geometry": GEOMETRYCOLLECTION_EMPTY_WKT,
        "bbox": False,
        "return_value": GEOMETRYCOLLECTION_EMPTY
    },
    21: {
        "wkt_geometry": POINT_EMPTY_WKT,
        "bbox": True,
        "return_value": POINT_EMPTY
    },
    22: {
        "wkt_geometry": LINESTRING_EMPTY_WKT,
        "bbox": True,
        "return_value": LINESTRING_EMPTY
    },
    23: {
        "wkt_geometry": POLYGON_EMPTY_WKT,
        "bbox": True,
        "return_value": POLYGON_EMPTY
    },
    24: {
        "wkt_geometry": MULTIPOINT_EMPTY_WKT,
        "bbox": True,
        "return_value": MULTIPOINT_EMPTY
    },
    25: {
        "wkt_geometry": MULTILINESTRING_EMPTY_WKT,
        "bbox": True,
        "return_value": MULTILINESTRING_EMPTY
    },
    26: {
        "wkt_geometry": MULTIPOLYGON_EMPTY_WKT,
        "bbox": True,
        "return_value": MULTIPOLYGON_EMPTY
    },
    27: {
        "wkt_geometry": GEOMETRYCOLLECTION_EMPTY_WKT,
        "bbox": True,
        "return_value": GEOMETRYCOLLECTION_EMPTY
    },
    28: {
        "wkt_geometry": "GEOMETRYCOLLECTION (POINT EMPTY,LINESTRING (8.919 44.4074,8.923 44.4075),POLYGON ((2.38 57.322,23.194 -20.28,-120.43 19.15,2.38 57.322),(-5.21 23.51,15.21 -10.81,-20.51 1.51,-5.21 23.51)),MULTIPOINT (-155.52 19.61,-156.22 20.74,-157.97 21.46),MULTILINESTRING ((3.75 9.25,-130.95 1.52),(23.15 -34.25,-1.35 -4.65,3.45 77.95)),MULTIPOLYGON (((3.78 9.28,-130.91 1.52,35.12 72.234,3.78 9.28)),((23.18 -34.29,-1.31 -4.61,3.41 77.91,23.18 -34.29))))",
        "bbox": False,
        "return_value":  {"type": "GeometryCollection", "geometries": [{"type": "Point", "coordinates": []}, {"type": "LineString", "coordinates": [[8.919, 44.4074], [8.923, 44.4075]]}, {"type": "Polygon", "coordinates": [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]}, {"type": "MultiPoint", "coordinates": [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]}, {"type": "MultiLineString", "coordinates": [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]}, {"type": "MultiPolygon", "coordinates": [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]}]}
    },
    29: {
        "wkt_geometry": "GEOMETRYCOLLECTION (POINT EMPTY,LINESTRING (8.919 44.4074,8.923 44.4075),POLYGON ((2.38 57.322,23.194 -20.28,-120.43 19.15,2.38 57.322),(-5.21 23.51,15.21 -10.81,-20.51 1.51,-5.21 23.51)),MULTIPOINT (-155.52 19.61,-156.22 20.74,-157.97 21.46),MULTILINESTRING ((3.75 9.25,-130.95 1.52),(23.15 -34.25,-1.35 -4.65,3.45 77.95)),MULTIPOLYGON EMPTY)",
        "bbox": False,
        "return_value":  {"type": "GeometryCollection", "geometries": [{"type": "Point", "coordinates": []}, {"type": "LineString", "coordinates": [[8.919, 44.4074], [8.923, 44.4075]]}, {"type": "Polygon", "coordinates": [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]}, {"type": "MultiPoint", "coordinates": [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]}, {"type": "MultiLineString", "coordinates": [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]}, {"type": "MultiPolygon", "coordinates": []}]}
    },
    30: {
        "wkt_geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT,
        "bbox": False,
        "return_value":  GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES
    },
    31: {
        "wkt_geometry": "GEOMETRYCOLLECTION (POINT EMPTY,LINESTRING (8.919 44.4074,8.923 44.4075),POLYGON ((2.38 57.322,23.194 -20.28,-120.43 19.15,2.38 57.322),(-5.21 23.51,15.21 -10.81,-20.51 1.51,-5.21 23.51)),MULTIPOINT (-155.52 19.61,-156.22 20.74,-157.97 21.46),MULTILINESTRING ((3.75 9.25,-130.95 1.52),(23.15 -34.25,-1.35 -4.65,3.45 77.95)),MULTIPOLYGON (((3.78 9.28,-130.91 1.52,35.12 72.234,3.78 9.28)),((23.18 -34.29,-1.31 -4.61,3.41 77.91,23.18 -34.29))))",
        "bbox": True,
        "return_value":  {'type': 'GeometryCollection', 'geometries': [{'type': 'Point', 'coordinates': []}, {'type': 'LineString', 'coordinates': [[8.919, 44.4074], [8.923, 44.4075]], 'bbox': (8.919, 44.4074, 8.923, 44.4075)}, {'type': 'Polygon', 'coordinates': [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]], 'bbox': (-120.43, -20.28, 23.194, 57.322)}, {'type': 'MultiPoint', 'coordinates': [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]], 'bbox': (-157.97, 19.61, -155.52, 21.46)}, {'type': 'MultiLineString', 'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]], 'bbox': (-130.95, -34.25, 23.15, 77.95)}, {'type': 'MultiPolygon', 'coordinates': [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]], 'bbox': (-130.91, -34.29, 35.12, 77.91)}], 'bbox': (-157.97, -34.29, 35.12, 77.95)}
    },
    32: {
        "wkt_geometry": "GEOMETRYCOLLECTION (POINT EMPTY,LINESTRING (8.919 44.4074,8.923 44.4075),POLYGON ((2.38 57.322,23.194 -20.28,-120.43 19.15,2.38 57.322),(-5.21 23.51,15.21 -10.81,-20.51 1.51,-5.21 23.51)),MULTIPOINT (-155.52 19.61,-156.22 20.74,-157.97 21.46),MULTILINESTRING ((3.75 9.25,-130.95 1.52),(23.15 -34.25,-1.35 -4.65,3.45 77.95)),MULTIPOLYGON EMPTY)",
        "bbox": True,
        "return_value":  {'type': 'GeometryCollection', 'geometries': [{'type': 'Point', 'coordinates': []}, {'type': 'LineString', 'coordinates': [[8.919, 44.4074], [8.923, 44.4075]], 'bbox': (8.919, 44.4074, 8.923, 44.4075)}, {'type': 'Polygon', 'coordinates': [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]], 'bbox': (-120.43, -20.28, 23.194, 57.322)}, {'type': 'MultiPoint', 'coordinates': [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]], 'bbox': (-157.97, 19.61, -155.52, 21.46)}, {'type': 'MultiLineString', 'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]], 'bbox': (-130.95, -34.25, 23.15, 77.95)}, {'type': 'MultiPolygon', 'coordinates': []}], 'bbox': (-157.97, -34.25, 23.194, 77.95)}
    },
    33: {
        "wkt_geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT,
        "bbox": True,
        "return_value":  GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WITH_BBOX
    },

}

force_rhr_parameters = {
    0: {
        "polygon_geometry": {'type': 'Polygon',
                             'coordinates': [[[0, 0], [5, 0], [0, 5], [0, 0]],
                                             [[1, 1], [1, 3], [3, 1], [1, 1]]]},
        "return_value": {'type': 'Polygon',
                         'coordinates': [[[0, 0], [0, 5], [5, 0], [0, 0]],
                                         [[1, 1], [3, 1], [1, 3], [1, 1]]]}
    },
    1: {
        "polygon_geometry": POLYGON,
        "return_value": {"type": "Polygon",
                         "coordinates": [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                                         [[-5.21, 23.51], [-20.51, 1.51], [15.21, -10.81], [-5.21, 23.51]]]}
    },
    2: {
        "polygon_geometry": MULTIPOLYGON,
        "return_value": {"type": "MultiPolygon",
                         "coordinates": [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
                                         [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]}
    },
    3: {
        "polygon_geometry": POLYGON_WITH_BBOX,
        "return_value": {"type": "Polygon",
                         "coordinates": [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                                         [[-5.21, 23.51], [-20.51, 1.51], [15.21, -10.81], [-5.21, 23.51]]],
                         'bbox': (-120.43, -20.28, 23.194, 57.322)}
    },
    4: {
        "polygon_geometry": MULTIPOLYGON_WITH_BBOX,
        "return_value": {"type": "MultiPolygon",
                         "coordinates": [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
                                         [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]],
                         'bbox': (-130.91, -34.29, 35.12, 77.91)}
    }
}

geometry_to_bbox_parameters = {
    0: {
        "geometry": POINT,
        "return_value": (-115.81, 37.24, -115.81, 37.24)
    },
    1: {
        "geometry": POINT_EMPTY,
        "return_value": ()
    },
    2: {
        "geometry": LINESTRING,
        "return_value": (8.919, 44.4074, 8.923, 44.4075)
    },
    3: {
        "geometry": LINESTRING_EMPTY,
        "return_value": ()
    },
    4: {
        "geometry": POLYGON,
        "return_value": (-120.43, -20.28, 23.194, 57.322)
    },
    5: {
        "geometry": POLYGON_EMPTY,
        "return_value": ()
    },
    6: {
        "geometry": MULTIPOINT,
        "return_value": (-157.97, 19.61, -155.52, 21.46)
    },
    7: {
        "geometry": MULTIPOINT_EMPTY,
        "return_value": ()
    },
    8: {
        "geometry": MULTILINESTRING,
        "return_value": (-130.95, -34.25, 23.15, 77.95)
    },
    9: {
        "geometry": MULTILINESTRING_EMPTY,
        "return_value": ()
    },
    10: {
        "geometry": MULTIPOLYGON,
        "return_value": (-130.91, -34.29, 35.12, 77.91)
    },
    11: {
        "geometry": MULTIPOLYGON_EMPTY,
        "return_value": ()
    },
    12: {
        "geometry": GEOMETRYCOLLECTION,
        "return_value": (-157.97, -34.29, 35.12, 77.95)
    },
    13: {
        "geometry": GEOMETRYCOLLECTION_EMPTY,
        "return_value": ()
    },
    14: {
        "geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
        "return_value": (-130.95, -34.25, 23.194, 77.95)
    },
}

reproject_geometry_parameters = {
    0: {
        "geometry": POINT_paris,
        "in_crs": 4326,
        "out_crs": 3857,
        "return_value": {'type': 'Point', 'coordinates': [261473.94261320567, 6250010.107098978]}
    },
    1: {
        "geometry": LINESTRING_loire,
        "in_crs": 4326,
        "out_crs": 3857,
        "return_value": {'type': 'LineString', 'coordinates': [[470240.59801040427, 5595801.966701181], [443334.7640540222, 5595190.4704749035], [431104.83952839405, 5615981.342168468], [435996.8093386453, 5650225.130840228], [475744.064046937, 5696087.347811333], [465348.628200153, 5743784.053461286], [443946.2602803036, 5782919.811943293], [446392.24518542923, 5857522.351549627], [387688.60746241396, 5915614.493046361], [328984.96973939857, 5979210.100579625], [319201.03011889604, 6031798.776039828], [199347.76976773964, 6089279.421310281], [151651.06411778968, 6039136.730755204], [77048.52451145765, 6007338.926988573], [11006.93207306538, 5974318.130769376], [-35466.78112432178, 6004892.942083446], [-106400.34337296533, 6004892.942083446], [-174887.92071648326, 5975541.123221938], [-225030.61127155885, 5991440.025105256], [-243375.49806000118, 5987771.047747566]]}
    },
    2: {
        "geometry": POLYGON_france,
        "in_crs": 4326,
        "out_crs": 3857,
        "return_value": {'type': 'Polygon', 'coordinates': [[[273950.30937407166, 6643295.002321239], [190786.8225997999, 6599267.274028976], [190786.8225997999, 6467184.089152193], [44027.72829226152, 6408480.451429176], [4891.96981025128, 6364452.723136914], [39135.75848201024, 6335100.90427541], [-122299.245256282, 6315533.025034403], [-141867.12449728712, 6388912.572188173], [-200570.76222030245, 6388912.572188173], [-176110.91316904608, 6315533.025034403], [-151651.06411778968, 6207909.689208877], [-288626.2188048255, 6183449.840157618], [-337545.9169073383, 6237261.508070383], [-513656.8300763844, 6217693.628829373], [-528332.7395071381, 6163881.960916613], [-489196.981025128, 6168773.930726867], [-469629.1017841229, 6134530.142055105], [-513656.8300763844, 6119854.23262435], [-484305.01121487666, 6061150.594901336], [-450061.2225431177, 6105178.3231935995], [-313086.06785608194, 6056258.625091084], [-225030.61127155885, 5953527.259075808], [-249490.46032281526, 5929067.41002455], [-136975.15468703583, 5826336.044009272], [-112515.30563577943, 5743172.557235001], [-73379.5471537692, 5640441.191219727], [-127191.21506653329, 5699144.82894274], [-127191.21506653329, 5523033.915773696], [-195678.7924100512, 5356706.942225151], [63595.607533266644, 5258867.546020124], [73379.5471537692, 5293111.334691888], [210354.70184080504, 5229515.727158617], [362005.76595859474, 5214839.817727863], [327761.9772868357, 5307787.244122639], [464737.1319738716, 5390950.730896909], [547900.6187481433, 5386058.76108666], [665307.8941941741, 5327355.123363646], [719119.5621069381, 5342031.032794398], [841418.8073632201, 5420302.549758417], [846310.7771734714, 5479006.187481432], [782715.1696402048, 5488790.127101937], [748471.3809684458, 5625765.281788972], [777823.1998299535, 5718712.708183747], [768039.260209451, 5836119.983629777], [684875.7734351791, 5782308.315717012], [679983.8036249279, 5860579.832681035], [758255.3205889483, 5938851.349645055], [841418.8073632201, 6031798.776039828], [851202.7469837227, 6114962.262814099], [914798.3545169894, 6271505.296742139], [748471.3809684458, 6291073.175983146], [714227.592296687, 6354668.783516413], [635956.0753326664, 6344884.843895908], [513656.8300763844, 6447616.209911188], [322870.00747658446, 6555239.545736713], [273950.30937407166, 6643295.002321239]]]}
    },
    3: {
        "geometry": MULTIPOINT_paris_tokyo,
        "in_crs": 4326,
        "out_crs": 3857,
        "return_value": {'type': 'MultiPoint', 'coordinates': [[261473.94261272336, 6250010.107094299], [15557242.848114086, 4257415.092871688]]}
    },
    4: {
        "geometry": MULTILINESTRING_loire_katsuragawa_river,
        "in_crs": 4326,
        "out_crs": 3857,
        "return_value": {'type': 'MultiLineString', 'coordinates': [[[470240.59801040427, 5595801.966701181], [443334.7640540222, 5595190.4704749035], [431104.83952839405, 5615981.342168468], [435996.8093386453, 5650225.130840228], [475744.064046937, 5696087.347811333], [465348.628200153, 5743784.053461286], [443946.2602803036, 5782919.811943293], [446392.24518542923, 5857522.351549627], [387688.60746241396, 5915614.493046361], [328984.96973939857, 5979210.100579625], [319201.03011889604, 6031798.776039828], [199347.76976773964, 6089279.421310281], [151651.06411778968, 6039136.730755204], [77048.52451145765, 6007338.926988573], [11006.93207306538, 5974318.130769376], [-35466.78112432178, 6004892.942083446], [-106400.34337296533, 6004892.942083446], [-174887.92071648326, 5975541.123221938], [-225030.61127155885, 5991440.025105256], [-243375.49806000118, 5987771.047747566]], [[15075140.029487316, 4120873.0689104223], [15084083.16179668, 4126223.6608903846], [15096313.086322308, 4135243.230228036], [15104262.537263967, 4148543.273149656], [15109918.87735707, 4153588.1170164766], [15110262.843984354, 4155919.4463791745], [15106899.614739805, 4163639.586235977], [15105065.126060963, 4163639.586235977], [15100937.526533565, 4167958.2783340896], [15092644.10896462, 4166888.1599380956], [15089252.215834467, 4171034.8687225697], [15085115.061678529, 4176481.0069878865], [15085678.784762133, 4179729.5806900063], [15082974.824886546, 4181449.4138264256], [15084637.33025175, 4184449.5671866178], [15085621.45699092, 4184755.315299758], [15085726.557904813, 4183828.516331799], [15087914.567839473, 4183508.4362758547], [15088588.16915124, 4181855.4855391905], [15091387.675312184, 4181329.9809697275], [15092431.518479703, 4182767.952564342], [15091777.026425011, 4183682.8082466335], [15093140.949648473, 4183494.1043330543], [15095223.858669247, 4182710.62479313], [15095988.228952097, 4181850.708224921], [15099141.25636886, 4182901.7173638414], [15098567.978656722, 4184841.306956577], [15100469.349735316, 4187115.308548062], [15103259.301267724, 4189274.6545971185], [15104014.116922041, 4190640.9664777154], [15106297.67314206, 4190870.277562572], [15107119.371196127, 4190144.125793864], [15107377.34616659, 4191443.5552747124], [15107931.514621656, 4192676.1023558103], [15108867.86821815, 4191271.5719610685], [15110071.75141364, 4192504.119042169], [15111356.848951686, 4191615.5385883516], [15112087.778034663, 4192284.3625858487], [15112637.169175461, 4191343.231675086], [15112938.139974333, 4191711.0848737084], [15114299.674540665, 4191854.404301744], [15114925.50270975, 4194090.187379087], [15114743.964767572, 4195962.894572071]]]}
    },
    5: {
        "geometry": MULTIPOLYGON_france_japan,
        "in_crs": 4326,
        "out_crs": 3857,
        "return_value": {'type': 'MultiPolygon', 'coordinates': [[[[273950.30937407166, 6643295.002321239], [190786.8225997999, 6599267.274028976], [190786.8225997999, 6467184.089152193], [44027.72829226152, 6408480.451429176], [4891.96981025128, 6364452.723136914], [39135.75848201024, 6335100.90427541], [-122299.245256282, 6315533.025034403], [-141867.12449728712, 6388912.572188173], [-200570.76222030245, 6388912.572188173], [-176110.91316904608, 6315533.025034403], [-151651.06411778968, 6207909.689208877], [-288626.2188048255, 6183449.840157618], [-337545.9169073383, 6237261.508070383], [-513656.8300763844, 6217693.628829373], [-528332.7395071381, 6163881.960916613], [-489196.981025128, 6168773.930726867], [-469629.1017841229, 6134530.142055105], [-513656.8300763844, 6119854.23262435], [-484305.01121487666, 6061150.594901336], [-450061.2225431177, 6105178.3231935995], [-313086.06785608194, 6056258.625091084], [-225030.61127155885, 5953527.259075808], [-249490.46032281526, 5929067.41002455], [-136975.15468703583, 5826336.044009272], [-112515.30563577943, 5743172.557235001], [-73379.5471537692, 5640441.191219727], [-127191.21506653329, 5699144.82894274], [-127191.21506653329, 5523033.915773696], [-195678.7924100512, 5356706.942225151], [63595.607533266644, 5258867.546020124], [73379.5471537692, 5293111.334691888], [210354.70184080504, 5229515.727158617], [362005.76595859474, 5214839.817727863], [327761.9772868357, 5307787.244122639], [464737.1319738716, 5390950.730896909], [547900.6187481433, 5386058.76108666], [665307.8941941741, 5327355.123363646], [719119.5621069381, 5342031.032794398], [841418.8073632201, 5420302.549758417], [846310.7771734714, 5479006.187481432], [782715.1696402048, 5488790.127101937], [748471.3809684458, 5625765.281788972], [777823.1998299535, 5718712.708183747], [768039.260209451, 5836119.983629777], [684875.7734351791, 5782308.315717012], [679983.8036249279, 5860579.832681035], [758255.3205889483, 5938851.349645055], [841418.8073632201, 6031798.776039828], [851202.7469837227, 6114962.262814099], [914798.3545169894, 6271505.296742139], [748471.3809684458, 6291073.175983146], [714227.592296687, 6354668.783516413], [635956.0753326664, 6344884.843895908], [513656.8300763844, 6447616.209911188], [322870.00747658446, 6555239.545736713], [273950.30937407166, 6643295.002321239]]], [[[15683655.211665604, 5090094.587566458], [15574808.883387512, 4961680.380047362], [15589484.792818267, 4786792.459330879], [15546680.056978568, 4662047.229169471], [15451286.645678667, 4551977.908438815], [15280067.702319872, 4402772.829226152], [15240931.94383786, 4446800.557518413], [15294743.611750625, 4505504.195241427], [15214026.10988148, 4493274.270715801], [15226256.034407109, 4407664.799036403], [15128416.638202084, 4297595.478305748], [15143092.547632836, 4251121.765108364], [15079496.940099569, 4226661.916057105], [15052591.106143188, 4278027.599064743], [14856912.313733136, 4229107.90096223], [14827560.494871631, 4243783.810392985], [14763964.887338363, 4229107.90096223], [14773748.826958867, 4194864.112290474], [14626989.732651327, 4087240.7764649442], [14568286.094928311, 4075010.851939317], [14585407.98926419, 4023645.168931676], [14661233.521323087, 4035875.0934573077], [14732167.08357173, 4004077.2896906715], [14732167.08357173, 4084794.7915598177], [14773748.826958867, 4067672.8972239406], [14847128.374112636, 4087240.7764649442], [14900940.042025398, 4077456.8368444405], [14969427.619368916, 4131268.504757204], [15028131.257091932, 4119038.5802315753], [15072158.985384192, 4131268.504757204], [15055037.091048315, 4075010.851939317], [15099064.819340575, 3955157.591588161], [15182228.306114847, 4052996.9877931853], [15236039.974027611, 4092132.746275194], [15216472.094786607, 4182634.187764844], [15304527.55137113, 4119038.5802315753], [15377907.0985249, 4121484.565136704], [15461070.585299172, 4194864.112290474], [15441502.706058165, 4116592.59532645], [15495314.373970928, 4163066.3085238407], [15527112.177737564, 4211986.006626353], [15573585.890934948, 4258459.7198237395], [15605383.69470158, 4241337.8254878605], [15571139.906029824, 4192418.1273853467], [15568693.9211247, 4155728.353808463], [15634735.513563093, 4194864.112290474], [15644519.453183593, 4253567.750013488], [15678763.241855353, 4265797.674539115], [15634735.513563093, 4329393.282072382], [15673871.2720451, 4432124.648087658], [15688547.181475855, 4593559.651825954], [15715453.015432237, 4647371.319738717], [15761926.728629624, 4630249.425402838], [15761926.728629624, 4715858.897082234], [15810846.426732136, 4806360.338571883], [15776602.638060376, 4933551.553638417], [15744804.834293745, 4967795.342310176], [15747250.81919887, 5080310.6479459535], [15720344.985242488, 5055850.798894699], [15683655.211665604, 5090094.587566458]]], [[[15796170.517301384, 5694252.85913249], [15747250.81919887, 5395842.700707159], [15664087.3324246, 5395842.700707159], [15649411.422993844, 5307787.244122639], [15576031.875840075, 5209947.847917612], [15590707.785270829, 5043620.874369067], [15703223.090906609, 5121892.391333091], [15634735.513563093, 5209947.847917612], [15659195.362614345, 5253975.576209875], [15781494.607870629, 5258867.546020124], [15977173.40028068, 5151244.210194599], [16187528.102121485, 5351814.972414901], [16172852.192690732, 5527925.885583947], [15962497.490849925, 5503466.03653269], [15796170.517301384, 5694252.85913249]]], [[[14930903.357113188, 4075010.851939317], [14901551.53825168, 4076845.3406181596], [14880149.170331832, 4056054.468924592], [14867307.74957992, 4027925.642515646], [14815942.066572282, 4014472.725537458], [14800043.164688963, 4043824.5443989635], [14782309.774126804, 4027925.642515646], [14770079.849601176, 3998573.823654139], [14698534.791126251, 3944150.6595150926], [14737059.05338198, 3956992.080267004], [14734613.068476856, 3936812.704799716], [14753569.45149158, 3931920.7349894657], [14752346.459039016, 3916633.3293324327], [14757238.428849267, 3884835.5255657965], [14771914.338280022, 3888504.5029234868], [14764576.383564644, 3864656.1500985096], [14788424.736389618, 3865879.1425510733], [14805546.6307255, 3862210.1651933836], [14806769.623178063, 3900734.4274491137], [14836732.93826585, 3927640.261405497], [14833675.457134444, 3949042.6293253475], [14884429.6439158, 3966776.019887508], [14916838.943908716, 3954546.0953618796], [14937629.815602284, 3926417.268952934], [14957197.694843289, 3978394.448186851], [15002448.415588113, 4007134.7708220785], [14981046.047668263, 4041378.5594938393], [14985326.521252232, 4057277.461377157], [14930903.357113188, 4075010.851939317]]], [[[14582962.004359066, 4024103.7911013905], [14571343.57605972, 4014090.540396031], [14527315.84776746, 4012026.7406323305], [14505913.479847606, 3971667.989697756], [14468000.713818159, 3955769.087814442], [14458828.27042394, 3971056.4934714776], [14454547.796839967, 3936201.208573437], [14411131.56477399, 3942316.1708362517], [14397067.151569517, 3913575.8482010225], [14423361.489299616, 3927028.7651792164], [14433145.42892012, 3902568.916127957], [14453324.804387407, 3856095.2029305706], [14447821.338350875, 3836527.3236895646], [14486957.096832883, 3867713.6312299175], [14488791.585511727, 3854872.210478006], [14501633.006263638, 3843253.782178663], [14507747.96852645, 3884835.5255657965], [14496129.540227106, 3920302.306690119], [14543826.245877055, 3867102.135003636], [14512639.938336704, 3832246.850105595], [14474727.172307255, 3824908.895390219], [14471058.194949567, 3788219.1218133355], [14496129.540227106, 3809621.4897331856], [14541380.260971928, 3843865.2784049446], [14509582.457205296, 3782104.1595505215], [14490626.074190572, 3788219.1218133355], [14485122.60815404, 3777212.18974027], [14519366.3968258, 3703221.1463602176], [14499798.517584795, 3683653.2671192153], [14546272.230782183, 3654301.4482577066], [14548718.215687307, 3705667.1312653455], [14568286.094928311, 3651855.4633525815], [14592745.943979567, 3690991.2218345907], [14622097.762841076, 3688545.236929464], [14661233.521323087, 3820628.4218062493], [14685693.370374342, 3891561.9840548933], [14634327.687366704, 3945373.651967656], [14673463.445848715, 3962495.5463035377], [14653895.56660771, 3982063.42554454], [14602529.883600071, 3964941.531208664], [14582962.004359066, 4024103.7911013905]]]]}
    },
    6: {
        "geometry": GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan,
        "in_crs": 4326,
        "out_crs": 3857,
        "return_value": {'type': 'GeometryCollection', 'geometries': [{'type': 'MultiPoint', 'coordinates': [[261473.94261320567, 6250010.107098978], [15557242.848115794, 4257415.092878098]], 'bbox': (2.348860390484333, 35.68537297134676, 139.75309029221532, 48.85332408262766)}, {'type': 'MultiLineString', 'coordinates': [[[470240.59801040427, 5595801.966701181], [443334.7640540222, 5595190.4704749035], [431104.83952839405, 5615981.342168468], [435996.8093386453, 5650225.130840228], [475744.064046937, 5696087.347811333], [465348.628200153, 5743784.053461286], [443946.2602803036, 5782919.811943293], [446392.24518542923, 5857522.351549627], [387688.60746241396, 5915614.493046361], [328984.96973939857, 5979210.100579625], [319201.03011889604, 6031798.776039828], [199347.76976773964, 6089279.421310281], [151651.06411778968, 6039136.730755204], [77048.52451145765, 6007338.926988573], [11006.93207306538, 5974318.130769376], [-35466.78112432178, 6004892.942083446], [-106400.34337296533, 6004892.942083446], [-174887.92071648326, 5975541.123221938], [-225030.61127155885, 5991440.025105256], [-243375.49806000118, 5987771.047747566]], [[15075140.029487316, 4120873.0689104223], [15084083.16179668, 4126223.6608903846], [15096313.086322308, 4135243.230228036], [15104262.537263967, 4148543.273149656], [15109918.87735707, 4153588.1170164766], [15110262.843984354, 4155919.4463791745], [15106899.614739805, 4163639.586235977], [15105065.126060963, 4163639.586235977], [15100937.526533565, 4167958.2783340896], [15092644.10896462, 4166888.1599380956], [15089252.215834467, 4171034.8687225697], [15085115.061678529, 4176481.0069878865], [15085678.784762133, 4179729.5806900063], [15082974.824886546, 4181449.4138264256], [15084637.33025175, 4184449.5671866178], [15085621.45699092, 4184755.315299758], [15085726.557904813, 4183828.516331799], [15087914.567839473, 4183508.4362758547], [15088588.16915124, 4181855.4855391905], [15091387.675312184, 4181329.9809697275], [15092431.518479703, 4182767.952564342], [15091777.026425011, 4183682.8082466335], [15093140.949648473, 4183494.1043330543], [15095223.858669247, 4182710.62479313], [15095988.228952097, 4181850.708224921], [15099141.25636886, 4182901.7173638414], [15098567.978656722, 4184841.306956577], [15100469.349735316, 4187115.308548062], [15103259.301267724, 4189274.6545971185], [15104014.116922041, 4190640.9664777154], [15106297.67314206, 4190870.277562572], [15107119.371196127, 4190144.125793864], [15107377.34616659, 4191443.5552747124], [15107931.514621656, 4192676.1023558103], [15108867.86821815, 4191271.5719610685], [15110071.75141364, 4192504.119042169], [15111356.848951686, 4191615.5385883516], [15112087.778034663, 4192284.3625858487], [15112637.169175461, 4191343.231675086], [15112938.139974333, 4191711.0848737084], [15114299.674540665, 4191854.404301744], [15114925.50270975, 4194090.187379087], [15114743.964767572, 4195962.894572071]]], 'bbox': (-2.186279296875, 34.68291096793206, 135.7796859741211, 47.89424772020999)}, {'type': 'MultiPolygon', 'coordinates': [[[[273950.30937407166, 6643295.002321239], [190786.8225997999, 6599267.274028976], [190786.8225997999, 6467184.089152193], [44027.72829226152, 6408480.451429176], [4891.96981025128, 6364452.723136914], [39135.75848201024, 6335100.90427541], [-122299.245256282, 6315533.025034403], [-141867.12449728712, 6388912.572188173], [-200570.76222030245, 6388912.572188173], [-176110.91316904608, 6315533.025034403], [-151651.06411778968, 6207909.689208877], [-288626.2188048255, 6183449.840157618], [-337545.9169073383, 6237261.508070383], [-513656.8300763844, 6217693.628829373], [-528332.7395071381, 6163881.960916613], [-489196.981025128, 6168773.930726867], [-469629.1017841229, 6134530.142055105], [-513656.8300763844, 6119854.23262435], [-484305.01121487666, 6061150.594901336], [-450061.2225431177, 6105178.3231935995], [-313086.06785608194, 6056258.625091084], [-225030.61127155885, 5953527.259075808], [-249490.46032281526, 5929067.41002455], [-136975.15468703583, 5826336.044009272], [-112515.30563577943, 5743172.557235001], [-73379.5471537692, 5640441.191219727], [-127191.21506653329, 5699144.82894274], [-127191.21506653329, 5523033.915773696], [-195678.7924100512, 5356706.942225151], [63595.607533266644, 5258867.546020124], [73379.5471537692, 5293111.334691888], [210354.70184080504, 5229515.727158617], [362005.76595859474, 5214839.817727863], [327761.9772868357, 5307787.244122639], [464737.1319738716, 5390950.730896909], [547900.6187481433, 5386058.76108666], [665307.8941941741, 5327355.123363646], [719119.5621069381, 5342031.032794398], [841418.8073632201, 5420302.549758417], [846310.7771734714, 5479006.187481432], [782715.1696402048, 5488790.127101937], [748471.3809684458, 5625765.281788972], [777823.1998299535, 5718712.708183747], [768039.260209451, 5836119.983629777], [684875.7734351791, 5782308.315717012], [679983.8036249279, 5860579.832681035], [758255.3205889483, 5938851.349645055], [841418.8073632201, 6031798.776039828], [851202.7469837227, 6114962.262814099], [914798.3545169894, 6271505.296742139], [748471.3809684458, 6291073.175983146], [714227.592296687, 6354668.783516413], [635956.0753326664, 6344884.843895908], [513656.8300763844, 6447616.209911188], [322870.00747658446, 6555239.545736713], [273950.30937407166, 6643295.002321239]]], [[[15683655.211665604, 5090094.587566458], [15574808.883387512, 4961680.380047362], [15589484.792818267, 4786792.459330879], [15546680.056978568, 4662047.229169471], [15451286.645678667, 4551977.908438815], [15280067.702319872, 4402772.829226152], [15240931.94383786, 4446800.557518413], [15294743.611750625, 4505504.195241427], [15214026.10988148, 4493274.270715801], [15226256.034407109, 4407664.799036403], [15128416.638202084, 4297595.478305748], [15143092.547632836, 4251121.765108364], [15079496.940099569, 4226661.916057105], [15052591.106143188, 4278027.599064743], [14856912.313733136, 4229107.90096223], [14827560.494871631, 4243783.810392985], [14763964.887338363, 4229107.90096223], [14773748.826958867, 4194864.112290474], [14626989.732651327, 4087240.7764649442], [14568286.094928311, 4075010.851939317], [14585407.98926419, 4023645.168931676], [14661233.521323087, 4035875.0934573077], [14732167.08357173, 4004077.2896906715], [14732167.08357173, 4084794.7915598177], [14773748.826958867, 4067672.8972239406], [14847128.374112636, 4087240.7764649442], [14900940.042025398, 4077456.8368444405], [14969427.619368916, 4131268.504757204], [15028131.257091932, 4119038.5802315753], [15072158.985384192, 4131268.504757204], [15055037.091048315, 4075010.851939317], [15099064.819340575, 3955157.591588161], [15182228.306114847, 4052996.9877931853], [15236039.974027611, 4092132.746275194], [15216472.094786607, 4182634.187764844], [15304527.55137113, 4119038.5802315753], [15377907.0985249, 4121484.565136704], [15461070.585299172, 4194864.112290474], [15441502.706058165, 4116592.59532645], [15495314.373970928, 4163066.3085238407], [15527112.177737564, 4211986.006626353], [15573585.890934948, 4258459.7198237395], [15605383.69470158, 4241337.8254878605], [15571139.906029824, 4192418.1273853467], [15568693.9211247, 4155728.353808463], [15634735.513563093, 4194864.112290474], [15644519.453183593, 4253567.750013488], [15678763.241855353, 4265797.674539115], [15634735.513563093, 4329393.282072382], [15673871.2720451, 4432124.648087658], [15688547.181475855, 4593559.651825954], [15715453.015432237, 4647371.319738717], [15761926.728629624, 4630249.425402838], [15761926.728629624, 4715858.897082234], [15810846.426732136, 4806360.338571883], [15776602.638060376, 4933551.553638417], [15744804.834293745, 4967795.342310176], [15747250.81919887, 5080310.6479459535], [15720344.985242488, 5055850.798894699], [15683655.211665604, 5090094.587566458]]], [[[15796170.517301384, 5694252.85913249], [15747250.81919887, 5395842.700707159], [15664087.3324246, 5395842.700707159], [15649411.422993844, 5307787.244122639], [15576031.875840075, 5209947.847917612], [15590707.785270829, 5043620.874369067], [15703223.090906609, 5121892.391333091], [15634735.513563093, 5209947.847917612], [15659195.362614345, 5253975.576209875], [15781494.607870629, 5258867.546020124], [15977173.40028068, 5151244.210194599], [16187528.102121485, 5351814.972414901], [16172852.192690732, 5527925.885583947], [15962497.490849925, 5503466.03653269], [15796170.517301384, 5694252.85913249]]], [[[14930903.357113188, 4075010.851939317], [14901551.53825168, 4076845.3406181596], [14880149.170331832, 4056054.468924592], [14867307.74957992, 4027925.642515646], [14815942.066572282, 4014472.725537458], [14800043.164688963, 4043824.5443989635], [14782309.774126804, 4027925.642515646], [14770079.849601176, 3998573.823654139], [14698534.791126251, 3944150.6595150926], [14737059.05338198, 3956992.080267004], [14734613.068476856, 3936812.704799716], [14753569.45149158, 3931920.7349894657], [14752346.459039016, 3916633.3293324327], [14757238.428849267, 3884835.5255657965], [14771914.338280022, 3888504.5029234868], [14764576.383564644, 3864656.1500985096], [14788424.736389618, 3865879.1425510733], [14805546.6307255, 3862210.1651933836], [14806769.623178063, 3900734.4274491137], [14836732.93826585, 3927640.261405497], [14833675.457134444, 3949042.6293253475], [14884429.6439158, 3966776.019887508], [14916838.943908716, 3954546.0953618796], [14937629.815602284, 3926417.268952934], [14957197.694843289, 3978394.448186851], [15002448.415588113, 4007134.7708220785], [14981046.047668263, 4041378.5594938393], [14985326.521252232, 4057277.461377157], [14930903.357113188, 4075010.851939317]]], [[[14582962.004359066, 4024103.7911013905], [14571343.57605972, 4014090.540396031], [14527315.84776746, 4012026.7406323305], [14505913.479847606, 3971667.989697756], [14468000.713818159, 3955769.087814442], [14458828.27042394, 3971056.4934714776], [14454547.796839967, 3936201.208573437], [14411131.56477399, 3942316.1708362517], [14397067.151569517, 3913575.8482010225], [14423361.489299616, 3927028.7651792164], [14433145.42892012, 3902568.916127957], [14453324.804387407, 3856095.2029305706], [14447821.338350875, 3836527.3236895646], [14486957.096832883, 3867713.6312299175], [14488791.585511727, 3854872.210478006], [14501633.006263638, 3843253.782178663], [14507747.96852645, 3884835.5255657965], [14496129.540227106, 3920302.306690119], [14543826.245877055, 3867102.135003636], [14512639.938336704, 3832246.850105595], [14474727.172307255, 3824908.895390219], [14471058.194949567, 3788219.1218133355], [14496129.540227106, 3809621.4897331856], [14541380.260971928, 3843865.2784049446], [14509582.457205296, 3782104.1595505215], [14490626.074190572, 3788219.1218133355], [14485122.60815404, 3777212.18974027], [14519366.3968258, 3703221.1463602176], [14499798.517584795, 3683653.2671192153], [14546272.230782183, 3654301.4482577066], [14548718.215687307, 3705667.1312653455], [14568286.094928311, 3651855.4633525815], [14592745.943979567, 3690991.2218345907], [14622097.762841076, 3688545.236929464], [14661233.521323087, 3820628.4218062493], [14685693.370374342, 3891561.9840548933], [14634327.687366704, 3945373.651967656], [14673463.445848715, 3962495.5463035377], [14653895.56660771, 3982063.42554454], [14602529.883600071, 3964941.531208664], [14582962.004359066, 4024103.7911013905]]]], 'bbox': (-4.74609375, 31.147006308556566, 145.4150390625, 51.12421275782688)}]}    }
}

if test_dependencies()['ogr']:
    geometry_to_ogr_geometry_parameters = {
        0: {
            "geometry": POINT,
            "return_value": ogr.CreateGeometryFromJson(str(POINT))
        },
        1: {
            "geometry": POINT_WITH_BBOX,
            "return_value": ogr.CreateGeometryFromJson(str(POINT))
        },
        2: {
            "geometry": POINT_EMPTY,
            "return_value": ogr.CreateGeometryFromWkt(POINT_EMPTY_WKT)
        },
        3: {
            "geometry": LINESTRING,
            "return_value": ogr.CreateGeometryFromJson(str(LINESTRING))
        },
        4: {
            "geometry": LINESTRING_WITH_BBOX,
            "return_value": ogr.CreateGeometryFromJson(str(LINESTRING))
        },
        5: {
            "geometry": LINESTRING_EMPTY,
            "return_value": ogr.CreateGeometryFromWkt(LINESTRING_EMPTY_WKT)
        },
        6: {
            "geometry": POLYGON,
            "return_value": ogr.CreateGeometryFromJson(str(POLYGON))
        },
        7: {
            "geometry": POLYGON_WITH_BBOX,
            "return_value": ogr.CreateGeometryFromJson(str(POLYGON))
        },
        8: {
            "geometry": POLYGON_EMPTY,
            "return_value": ogr.CreateGeometryFromWkt(POLYGON_EMPTY_WKT)
        },
        9: {
            "geometry": MULTIPOINT,
            "return_value": ogr.CreateGeometryFromJson(str(MULTIPOINT))
        },
        10: {
            "geometry": MULTIPOINT_WITH_BBOX,
            "return_value": ogr.CreateGeometryFromJson(str(MULTIPOINT))
        },
        11: {
            "geometry": MULTIPOINT_EMPTY,
            "return_value": ogr.CreateGeometryFromWkt(MULTIPOINT_EMPTY_WKT)
        },
        12: {
            "geometry": MULTILINESTRING,
            "return_value": ogr.CreateGeometryFromJson(str(MULTILINESTRING))
        },
        13: {
            "geometry": MULTILINESTRING_WITH_BBOX,
            "return_value": ogr.CreateGeometryFromJson(str(MULTILINESTRING))
        },
        14: {
            "geometry": MULTILINESTRING_EMPTY,
            "return_value": ogr.CreateGeometryFromWkt(MULTILINESTRING_EMPTY_WKT)
        },
        15: {
            "geometry": MULTIPOLYGON,
            "return_value": ogr.CreateGeometryFromJson(str(MULTIPOLYGON))
        },
        16: {
            "geometry": MULTIPOLYGON_WITH_BBOX,
            "return_value": ogr.CreateGeometryFromJson(str(MULTIPOLYGON))
        },
        17: {
            "geometry": MULTIPOLYGON_EMPTY,
            "return_value": ogr.CreateGeometryFromWkt(MULTIPOLYGON_EMPTY_WKT)
        },
        18: {
            "geometry": GEOMETRYCOLLECTION,
            "return_value": ogr.CreateGeometryFromJson(str(GEOMETRYCOLLECTION))
        },
        19: {
            "geometry": GEOMETRYCOLLECTION_WITH_BBOX,
            "return_value": ogr.CreateGeometryFromJson(str(GEOMETRYCOLLECTION))
        },
        20: {
            "geometry": GEOMETRYCOLLECTION_EMPTY,
            "return_value": ogr.CreateGeometryFromWkt(GEOMETRYCOLLECTION_EMPTY_WKT)
        },
        21: {
            "geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
            "return_value": ogr.CreateGeometryFromWkt(GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT)
        },
    }


    ogr_geometry_to_geometry_parameters = {
        0: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(POINT)),
            "bbox": False,
            "return_value": POINT,
        },
        1: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(POINT)),
            "bbox": True,
            "return_value": POINT_WITH_BBOX,
        },
        2: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(POINT_EMPTY_WKT),
            "bbox": True,
            "return_value": POINT_EMPTY,
        },
        3: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(LINESTRING)),
            "bbox": False,
            "return_value": LINESTRING,
        },
        4: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(LINESTRING)),
            "bbox": True,
            "return_value": LINESTRING_WITH_BBOX,
        },
        5: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(LINESTRING_EMPTY_WKT),
            "bbox": False,
            "return_value": LINESTRING_EMPTY,
        },
        6: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(POLYGON)),
            "bbox": False,
            "return_value": POLYGON,
        },
        7: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(POLYGON)),
            "bbox": True,
            "return_value": POLYGON_WITH_BBOX,
        },
        8: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(POLYGON_EMPTY_WKT),
            "bbox": True,
            "return_value": POLYGON_EMPTY,
        },
        9: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(MULTIPOINT)),
            "bbox": False,
            "return_value": MULTIPOINT,
        },
        10: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(MULTIPOINT)),
            "bbox": True,
            "return_value": MULTIPOINT_WITH_BBOX,
        },
        11: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(MULTIPOINT_EMPTY_WKT),
            "bbox": False,
            "return_value": MULTIPOINT_EMPTY,
        },
        12: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(MULTILINESTRING)),
            "bbox": False,
            "return_value": MULTILINESTRING,
        },
        13: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(MULTILINESTRING)),
            "bbox": True,
            "return_value": MULTILINESTRING_WITH_BBOX,
        },
        14: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(MULTILINESTRING_EMPTY_WKT),
            "bbox": True,
            "return_value": MULTILINESTRING_EMPTY,
        },
        15: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(MULTIPOLYGON)),
            "bbox": False,
            "return_value": MULTIPOLYGON,
        },
        16: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(MULTIPOLYGON)),
            "bbox": True,
            "return_value": MULTIPOLYGON_WITH_BBOX,
        },
        17: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(MULTIPOLYGON_EMPTY_WKT),
            "bbox": True,
            "return_value": MULTIPOLYGON_EMPTY,
        },
        18: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(GEOMETRYCOLLECTION)),
            "bbox": False,
            "return_value": GEOMETRYCOLLECTION,
        },
        19: {
            "ogr_geometry": ogr.CreateGeometryFromJson(str(GEOMETRYCOLLECTION)),
            "bbox": True,
            "return_value": GEOMETRYCOLLECTION_WITH_BBOX,
        },
        20: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(GEOMETRYCOLLECTION_EMPTY_WKT),
            "bbox": True,
            "return_value": GEOMETRYCOLLECTION_EMPTY,
        },
        21: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT),
            "bbox": False,
            "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
        },
        22: {
            "ogr_geometry": ogr.CreateGeometryFromWkt(GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT),
            "bbox": True,
            "return_value": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WITH_BBOX,
        },
    }


def test_all():

    # geometry_type_to_2d_geometry_type
    print(test_function(geometry_type_to_2d_geometry_type, geometry_type_to_2d_geometry_type_parameters))

    # geometry_to_2d_geometry
    print(test_function(geometry_to_2d_geometry, geometry_to_2d_geometry_parameters))

    # geometry_to_geometry_collection
    print(test_function(geometry_to_geometry_collection, geometry_to_geometry_collection_parameters))

    # multi_geometry_to_single_geometry
    print(test_function(multi_geometry_to_single_geometry, multi_geometry_to_single_geometry_parameters))

    # single_geometry_to_multi_geometry
    print(test_function(single_geometry_to_multi_geometry, single_geometry_to_multi_geometry_parameters))

    # geometry_to_multi_geometry
    print(test_function(geometry_to_multi_geometry, geometry_to_multi_geometry_parameters))

    # geometry_to_wkb
    print(test_function(geometry_to_wkb, geometry_to_wkb_parameters))

    # wkb_to_geometry
    print(test_function(wkb_to_geometry, wkb_to_geometry_parameters))

    # geometry_to_wkt
    print(test_function(geometry_to_wkt, geometry_to_wkt_parameters))

    # wkt_to_geometry
    print(test_function(wkt_to_geometry, wkt_to_geometry_parameters))

    # force_rhr
    print(test_function(force_rhr, force_rhr_parameters))

    # geometry_to_bbox_parameters
    print(test_function(geometry_to_bbox, geometry_to_bbox_parameters))

    # reproject_geometry
    print(test_function(reproject_geometry, reproject_geometry_parameters))

    if test_dependencies()['ogr']:
        # geometry_to_ogr_geometry
        print(test_function(geometry_to_ogr_geometry, geometry_to_ogr_geometry_parameters))

        # ogr_geometry_to_geometry
        print(test_function(ogr_geometry_to_geometry, ogr_geometry_to_geometry_parameters))


if __name__ == '__main__':
    test_all()
