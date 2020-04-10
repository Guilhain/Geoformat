import geoformat

from tests.data.geometries import \
    POINT,\
    MULTIPOINT, \
    LINESTRING,\
    MULTILINESTRING,\
    POLYGON, \
    MULTIPOLYGON, \
    GEOMETRYCOLLECTION

from tests.test_all import test_function

multi_geom_to_single_geom_parameters = {
    0: {
        'geometry': POINT,
        'return_value': (POINT, )
    },
    1: {
        'geometry': LINESTRING,
        'return_value': (LINESTRING, )
    },
    2: {
        'geometry': POLYGON,
        'return_value': (POLYGON, )
    },
    3: {
        'geometry': MULTIPOINT,
        'return_value': (
            {"type": "Point", "coordinates": [-155.52, 19.61]},
            {"type": "Point", "coordinates": [-156.22, 20.74]},
            {"type": "Point", "coordinates": [-157.97, 21.46]}
        )
    },
    4: {
        'geometry': MULTILINESTRING,
        'return_value': (
            {"type": "LineString", "coordinates": [[3.75, 9.25], [-130.95, 1.52]]},
            {"type": "LineString", "coordinates": [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]}
        )
    },
    5: {
        'geometry': MULTIPOLYGON,
        'return_value': (
            {"type": "Polygon", "coordinates": [[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]]},
            {"type": "Polygon", "coordinates": [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]}
        )
    },
    # 6: {
    #     'geometry': GEOMETRYCOLLECTION
    #     'return_value':
    # },
}

# multi_geometry_to_single_geometry
print(test_function(geoformat.multi_geometry_to_single_geometry, multi_geom_to_single_geom_parameters))
