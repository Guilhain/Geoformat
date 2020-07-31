
from geoformat_lib.conversion.geometry_conversion import (
    bbox_to_envelope,
    envelope_to_bbox,
    geometry_to_geometry_collection,
    format_coordinates,
    multi_geometry_to_single_geometry,
    geometry_to_multi_geometry,
    wkb_to_geometry,
    geometry_to_wkb,
    wkt_to_geometry,
    geometry_to_wkt,
    force_rhr
)

from tests.data.coordinates import (
    coordinates_with_list,
    coordinates_with_tuple,
    coordinates_with_duplicated_coordinates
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
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT
)
from tests.test_all import test_function

envelope_to_bbox_parameters = {
    0: {
        "envelope": (-10, 10, -10, 10),
        "return_value": (-10, -10, 10, 10)
    },
    1: {
        "envelope": (0, 10, 0, 10),
        "return_value": (0, 0, 10, 10)
    },
    2: {
        "envelope": (-10, 0, -10,  0),
        "return_value": (-10, -10, 0, 0)
    },
    3: {
        "envelope": (-10, -10, 10, 10),
        "return_value": (-10, 10, -10, 10)
    },
    4: {
        "envelope": (0, 0, 10, 10),
        "return_value":  (0, 10, 0, 10)
    },
    5: {
        "envelope": (-10, -10, 0, 0),
        "return_value": (-10, 0, -10, 0)
    }
}

bbox_to_envelope_parameters = {
    0: {
        "bbox": (-10, 10, -10, 10),
        "return_value": (-10, -10, 10, 10)
    },
    1: {
        "bbox": (0, 10, 0, 10),
        "return_value": (0, 0, 10, 10)
    },
    2: {
        "bbox": (-10, 0, -10, 0),
        "return_value": (-10, -10, 0, 0)
    },
    3: {
        "bbox": (-10, -10, 10, 10),
        "return_value": (-10, 10, -10, 10)
    },
    4: {
        "bbox": (0, 0, 10, 10),
        "return_value":  (0, 10, 0, 10)
    },
    5: {
        "bbox": (-10, -10, 0, 0),
        "return_value": (-10, 0, -10, 0)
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
    }
}

format_coordinates_parameters = {
    0: {
        "coordinates_list_tuple": coordinates_with_list,
        "format_to_type": list,
        "precision": None,
        "delete_duplicate_following_coordinates": False,
        "return_value": [[[650942.200000008, 6857645.800000944], [645325.1000000088, 6859675.200000941], [643644.0000000091, 6863500.900000929]], [[670055.5000000049, 6856451.100000947], [671600.3000000048, 6851282.800000963]]]
    },
    1: {
        "coordinates_list_tuple": coordinates_with_tuple,
        "format_to_type": list,
        "precision": None,
        "delete_duplicate_following_coordinates": False,
        "return_value": [[[650942.200000008, 6857645.800000944], [645325.1000000088, 6859675.200000941], [643644.0000000091, 6863500.900000929]], [[670055.5000000049, 6856451.100000947], [671600.3000000048, 6851282.800000963]]]
    },
    2: {
        "coordinates_list_tuple": coordinates_with_list,
        "format_to_type": tuple,
        "precision": None,
        "delete_duplicate_following_coordinates": False,
        "return_value": (((650942.200000008, 6857645.800000944), (645325.1000000088, 6859675.200000941), (643644.0000000091, 6863500.900000929)), ((670055.5000000049, 6856451.100000947), (671600.3000000048, 6851282.800000963)))

    },
    3: {
        "coordinates_list_tuple": coordinates_with_tuple,
        "format_to_type": tuple,
        "precision": None,
        "delete_duplicate_following_coordinates": False,
        "return_value": (((650942.200000008, 6857645.800000944), (645325.1000000088, 6859675.200000941), (643644.0000000091, 6863500.900000929)), ((670055.5000000049, 6856451.100000947), (671600.3000000048, 6851282.800000963)))

    },
    4: {
        "coordinates_list_tuple": coordinates_with_list,
        "format_to_type": list,
        "precision": 0,
        "delete_duplicate_following_coordinates": False,
        "return_value": [[[650942., 6857646.], [645325., 6859675.], [643644., 6863501.]], [[670056., 6856451.], [671600., 6851283.]]]
    },
    5: {
        "coordinates_list_tuple": coordinates_with_tuple,
        "format_to_type": list,
        "precision": 0,
        "delete_duplicate_following_coordinates": False,
        "return_value": [[[650942., 6857646.], [645325., 6859675.], [643644., 6863501.]], [[670056., 6856451.], [671600., 6851283.]]]
    },
    6: {
        "coordinates_list_tuple": coordinates_with_list,
        "format_to_type": tuple,
        "precision": 0,
        "delete_duplicate_following_coordinates": False,
        "return_value": (((650942., 6857646.), (645325., 6859675.), (643644., 6863501.)), ((670056., 6856451.), (671600., 6851283.)))
    },
    7: {
        "coordinates_list_tuple": coordinates_with_tuple,
        "format_to_type": tuple,
        "precision": 0,
        "delete_duplicate_following_coordinates": False,
        "return_value": (((650942., 6857646.), (645325., 6859675.), (643644., 6863501.)), ((670056., 6856451.), (671600., 6851283.)))
    },
    8: {
        "coordinates_list_tuple": coordinates_with_list,
        "format_to_type": list,
        "precision": 1,
        "delete_duplicate_following_coordinates": False,
        "return_value": [[[650942.2, 6857645.8], [645325.1, 6859675.2], [643644.0, 6863500.9]], [[670055.5, 6856451.1], [671600.3, 6851282.8]]]
    },
    9: {
        "coordinates_list_tuple": coordinates_with_tuple,
        "format_to_type": list,
        "precision": 1,
        "delete_duplicate_following_coordinates": False,
        "return_value": [[[650942.2, 6857645.8], [645325.1, 6859675.2], [643644.0, 6863500.9]], [[670055.5, 6856451.1], [671600.3, 6851282.8]]]
    },
    10: {
        "coordinates_list_tuple": coordinates_with_duplicated_coordinates,
        "format_to_type": None,
        "precision": None,
        "delete_duplicate_following_coordinates": True,
        "return_value": [[[650942.200000008, 6857645.800000944], [645325.1000000088, 6859675.200000941], [643644.0000000091, 6863500.900000929]], [[670055.5000000049, 6856451.100000947], [671600.3000000048, 6851282.800000963]], [[799606.7999999593, 6263118.800002612], [825917.6999999485, 6262029.800002615]], [[869889.3999999303, 6258065.200002626], [866898.8999999315, 6258271.7000026265], [866104.2999999323, 6264876.400002609], [862373.7999999337, 6265459.30000261]]]
    },
    11: {
        "coordinates_list_tuple": coordinates_with_duplicated_coordinates,
        "format_to_type": list,
        "precision": None,
        "delete_duplicate_following_coordinates": True,
        "return_value": [[[650942.200000008, 6857645.800000944], [645325.1000000088, 6859675.200000941], [643644.0000000091, 6863500.900000929]], [[670055.5000000049, 6856451.100000947], [671600.3000000048, 6851282.800000963]], [[799606.7999999593, 6263118.800002612], [825917.6999999485, 6262029.800002615]], [[869889.3999999303, 6258065.200002626], [866898.8999999315, 6258271.7000026265], [866104.2999999323, 6264876.400002609], [862373.7999999337, 6265459.30000261]]]
    },
    12: {
        "coordinates_list_tuple": coordinates_with_duplicated_coordinates,
        "format_to_type": tuple,
        "precision": None,
        "delete_duplicate_following_coordinates": True,
        "return_value": (((650942.200000008, 6857645.800000944), (645325.1000000088, 6859675.200000941), (643644.0000000091, 6863500.900000929)), ((670055.5000000049, 6856451.100000947), (671600.3000000048, 6851282.800000963)), ((799606.7999999593, 6263118.800002612), (825917.6999999485, 6262029.800002615)), ((869889.3999999303, 6258065.200002626), (866898.8999999315, 6258271.7000026265), (866104.2999999323, 6264876.400002609), (862373.7999999337, 6265459.30000261)))
    },
    13: {
        "coordinates_list_tuple": coordinates_with_duplicated_coordinates,
        "format_to_type": list,
        "precision": 2,
        "delete_duplicate_following_coordinates": True,
        "return_value": [[[650942.2, 6857645.8], [645325.1, 6859675.2], [643644., 6863500.9]], [[670055.5, 6856451.1], [671600.3, 6851282.8]], [[799606.8, 6263118.8], [825917.7, 6262029.8]], [[869889.4, 6258065.2], [866898.9, 6258271.7], [866104.3, 6264876.4], [862373.8, 6265459.3]]]
    },
    14: {
        "coordinates_list_tuple": [[[[650942.200000008, 6857645.800000944], [645325.1000000088, 6859675.200000941],
                                     [645325.1000000088, 6859675.200000941], [643644.0000000091, 6863500.900000929]],
                                    [[670055.5000000049, 6856451.100000947], [671600.3000000048, 6851282.800000963],
                                     [671600.3000000048, 6851282.800000963]],
                                    [[799606.7999999593, 6263118.800002612], [799606.7999999593, 6263118.800002612],
                                     [825917.6999999485, 6262029.800002615]],
                                    [[869889.3999999303, 6258065.200002626], [869889.3999999303, 6258065.200002626],
                                     [866898.8999999315, 6258271.7000026265], [866898.8999999315, 6258271.7000026265],
                                     [866898.8999999315, 6258271.7000026265], [866104.2999999323, 6264876.400002609],
                                     [862373.7999999337, 6265459.30000261], [862373.7999999337, 6265459.30000261],
                                     [862373.7999999337, 6265459.30000261], [862373.7999999337, 6265459.30000261]]], [
                                       [[650952.200000008, 6857635.800000944], [645335.1000000088, 6859665.200000941],
                                        [645335.1000000088, 6859665.200000941], [643654.0000000091, 6863490.900000929]],
                                       [[670065.5000000049, 6856441.100000947], [671610.3000000048, 6851272.800000963],
                                        [671610.3000000048, 6851272.800000963]],
                                       [[799616.7999999593, 6263108.800002612], [799616.7999999593, 6263108.800002612],
                                        [825927.6999999485, 6262019.800002615]],
                                       [[869899.3999999303, 6258055.200002626], [869899.3999999303, 6258055.200002626],
                                        [866908.8999999315, 6258261.7000026265],
                                        [866908.8999999315, 6258261.7000026265],
                                        [866908.8999999315, 6258261.7000026265], [866114.2999999323, 6264866.400002609],
                                        [862383.7999999337, 6265449.30000261], [862383.7999999337, 6265449.30000261],
                                        [862383.7999999337, 6265449.30000261], [862383.7999999337, 6265449.30000261]]]],
        "format_to_type": list,
        "precision": None,
        "delete_duplicate_following_coordinates": True,
        "return_value": [[[[650942.200000008, 6857645.800000944], [645325.1000000088, 6859675.200000941],
                           [643644.0000000091, 6863500.900000929]],
                          [[670055.5000000049, 6856451.100000947], [671600.3000000048, 6851282.800000963]],
                          [[799606.7999999593, 6263118.800002612], [825917.6999999485, 6262029.800002615]],
                          [[869889.3999999303, 6258065.200002626], [866898.8999999315, 6258271.7000026265],
                           [866104.2999999323, 6264876.400002609], [862373.7999999337, 6265459.30000261]]], [
                             [[650952.200000008, 6857635.800000944], [645335.1000000088, 6859665.200000941],
                              [643654.0000000091, 6863490.900000929]],
                             [[670065.5000000049, 6856441.100000947], [671610.3000000048, 6851272.800000963]],
                             [[799616.7999999593, 6263108.800002612], [825927.6999999485, 6262019.800002615]],
                             [[869899.3999999303, 6258055.200002626], [866908.8999999315, 6258261.7000026265],
                              [866114.2999999323, 6264866.400002609], [862383.7999999337, 6265449.30000261]]]]
    },
    15: {
        "coordinates_list_tuple": [[438589.8, 6789320.8], [438565.2, 6789230.3], [438550.0, 6789190.5], [438519.7, 6789145.7], [438479.5, 6789106.1], [438477.2, 6789075.9], [438477.2, 6789075.9]],
        "format_to_type": None,
        "precision": None,
        "delete_duplicate_following_coordinates": True,
        "return_value": [[438589.8, 6789320.8], [438565.2, 6789230.3], [438550.0, 6789190.5], [438519.7, 6789145.7], [438479.5, 6789106.1], [438477.2, 6789075.9]]
    },
    16: {
        "coordinates_list_tuple": [
        [
            [650942.200000008, 6857645.800000944],
            [645325.1000000088, 6859675.200000941],
            [645325.1000000088, 6859675.200000941],
            [643644.0000000091, 6863500.900000929],
        ],
        [
            [670055.5000000049, 6856451.100000947],
            [671600.3000000048, 6851282.800000963],
            [671600.3000000048, 6851282.800000963],
        ],
        [
            [799606.7999999593, 6263118.800002612],
            [799606.7999999593, 6263118.800002612],
            [825917.6999999485, 6262029.800002615],
        ],
        [
            [869889.3999999303, 6258065.200002626],
            [869889.3999999303, 6258065.200002626],
            [866898.8999999315, 6258271.7000026265],
            [866898.8999999315, 6258271.7000026265],
            [866898.8999999315, 6258271.7000026265],
            [866104.2999999323, 6264876.400002609],
            [862373.7999999337, 6265459.30000261],
            [862373.7999999337, 6265459.30000261],
            [862373.7999999337, 6265459.30000261],
            [862373.7999999337, 6265459.30000261],
        ]],
        "format_to_type": None,
        "precision": None,
        "delete_duplicate_following_coordinates": True,
        "return_value": [
        [
            [650942.200000008, 6857645.800000944],
            [645325.1000000088, 6859675.200000941],
            [643644.0000000091, 6863500.900000929],
        ],
        [
            [670055.5000000049, 6856451.100000947],
            [671600.3000000048, 6851282.800000963],
        ],
        [
            [799606.7999999593, 6263118.800002612],
            [825917.6999999485, 6262029.800002615],
        ],
        [
            [869889.3999999303, 6258065.200002626],
            [866898.8999999315, 6258271.7000026265],
            [866104.2999999323, 6264876.400002609],
            [862373.7999999337, 6265459.30000261],
        ]]
    },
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

# bbox_to_envelope
print(test_function(bbox_to_envelope, bbox_to_envelope_parameters))

# envelope_to_bbox
print(test_function(envelope_to_bbox, envelope_to_bbox_parameters))

# geometry_to_geometry_collection
print(test_function(geometry_to_geometry_collection, geometry_to_geometry_collection_parameters))

# format_coordinates
print(test_function(format_coordinates, format_coordinates_parameters))

# multi_geometry_to_single_geometry
print(test_function(multi_geometry_to_single_geometry, multi_geometry_to_single_geometry_parameters))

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
