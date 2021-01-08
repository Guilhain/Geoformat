import datetime

from tests.test_all import test_function

from tests.data.geolayers import (
    geolayer_fr_dept_geometry_only,
    geolayer_fr_dept_data_and_geometry,
    geolayer_fr_dept_data_only,
    geolayer_attributes_only,
    geolayer_attributes_only_boolean_false,
    geolayer_attributes_to_force_only,
    feature_list_data_and_geometry_geolayer,
    feature_list_data_and_geometry_serialized_geolayer,
    geolayer_fields_with_bytes_values,
    geolayer_fields_with_bytes_values_forced
)

from tests.data.fields_metadata import (
    geolayer_attributes_only_fields_metadata,
    geolayer_attributes_only_fields_metadata_without_index,
    geolayer_data_fields_metadata
)

from tests.data.features import (
    feature_list_structure_alpha,
    feature_list_attribute_only,
    feature_list_geometry_only,
    feature_list_data_and_geometry,
    feature_list_geometry_only_with_all_geometries,
    feature_list_bytes_attributes,
    feature_dpt_data_and_geometry_a,
    feature_dpt_data_and_geometry_b,
    feature_dpt_data_and_geometry_c,
    feature_dpt_data_and_geometry_d,
    feature_geometry_only_point,
    feature_geometry_only_point_empty,
    feature_geometry_only_linestring,
    feature_geometry_only_linestring_empty,
    feature_geometry_only_polygon,
    feature_geometry_only_polygon_empty,
    feature_geometry_only_multipoint,
    feature_geometry_only_multipoint_empty,
    feature_geometry_only_multilinestring,
    feature_geometry_only_multilinestring_empty,
    feature_geometry_only_multipolygon,
    feature_geometry_only_multipolygon_empty,
    feature_geometry_only_collection,
    feature_geometry_only_collection_empty,
    feature_geometry_only_collection_with_empty_geometries,
    date_time_value,
    date_value,
    time_value,
    feature_attributes_bytes_only_a
)

from tests.data.coordinates import (
    point_coordinates,
    linestring_coordinates,
    polygon_coordinates,
    multipoint_coordinates,
    multilinestring_coordinates,
    multipolygon_coordinates
)

from geoformat_lib.conversion.fields_conversion import (
    features_geometry_ref_scan,
    geometries_scan_to_metadata,
    features_fields_type_scan,
    update_field_index,
    reorder_metadata_field_index_after_field_drop,
    fields_scan_to_fields_metadata,
    feature_list_to_geolayer,
    drop_field,
    recast_field
)

from tests.data.geometries import (
    POINT_WKB_BIG_ENDIAN,
    GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
    POINT_WKB_HEX_BIG_ENDIAN,
    GEOMETRYCOLLECTION_WKB_HEX_BIG_ENDIAN
)



features_geometry_ref_scan_parameters = {
    0: {
        'geolayer_or_feature_list': geolayer_fr_dept_geometry_only,
        'extent': False,
        'return_value': {'type': {'Polygon', 'MultiPolygon'}, "extent": None},
    },
    1: {
        'geolayer_or_feature_list': geolayer_fr_dept_data_and_geometry,
        'extent': False,
        'return_value': {'type': {'Polygon', 'MultiPolygon'}, "extent": None},
    },
    2: {
        'geolayer_or_feature_list': geolayer_fr_dept_data_only,
        'extent': False,
        'return_value': {'type': None, "extent": None},
    },
    3: {
        'geolayer_or_feature_list': feature_list_geometry_only,
        'extent': False,
        'return_value': {'type': {'Polygon', "MultiPolygon"}, "extent": None},
    },
    4: {
        'geolayer_or_feature_list': feature_list_geometry_only_with_all_geometries,
        'extent': False,
        'return_value': {'type': {'Point', 'LineString', 'Polygon', 'MultiPoint', 'MultiLineString', 'MultiPolygon', 'GeometryCollection'}, "extent": None},
    },
    5: {
        'geolayer_or_feature_list': geolayer_fr_dept_geometry_only,
        'extent': False,
        'return_value': {'type': {'Polygon', 'MultiPolygon'}, "extent": None},
    },
    6: {
        'geolayer_or_feature_list': geolayer_fr_dept_data_and_geometry,
        'extent': True,
        'return_value': {'type': {'Polygon', 'MultiPolygon'}, "extent": (124277.0, 6050136.0, 1242213.0, 7110430.0)},
    },
    7: {
        'geolayer_or_feature_list': geolayer_fr_dept_data_only,
        'extent': True,
        'return_value': {'type': None, "extent": None},
    },
    8: {
        'geolayer_or_feature_list': feature_list_geometry_only,
        'extent': True,
        'return_value': {'type': {'Polygon', 'MultiPolygon'}, "extent": (202166.0, 6704696.0, 790134.0, 6997000.0)},
    },
    9: {
        'geolayer_or_feature_list': feature_list_geometry_only_with_all_geometries,
        'extent': True,
        'return_value': {'type': {'Point', 'LineString', 'Polygon', 'MultiPoint', 'MultiLineString', 'MultiPolygon', 'GeometryCollection'}, "extent": (-157.97, -34.29, 35.12, 77.95)},
    }
}

geometries_scan_to_metadata_parameters = {
    0: {
        "geometry_scan": {'type': {'Polygon', 'MultiPolygon'}, "extent": None},
        "extent": False,
        "crs": None,
        "return_value": {'type': {'Polygon', 'MultiPolygon'}}
    },
    1: {
        "geometry_scan": {'type': {'Polygon', 'MultiPolygon'}, "extent": None},
        "extent": True,
        "crs": None,
        "return_value":  {'type': {'Polygon', 'MultiPolygon'}}
    },
    2: {
        "geometry_scan": {'type': None, "extent": None},
        "extent": False,
        "crs": None,
        "return_value": None
    },
    3: {
        "geometry_scan": {'type': None, "extent": None},
        "extent": True,
        "crs": None,
        "return_value": None
    },
    4: {
        "geometry_scan": {'type': {'Polygon'}, "extent": None},
        "crs": None,
        "extent": True,
        "return_value":  {'type': {'Polygon'}}
    },
    5: {
        "geometry_scan": {'type': {'Point', 'LineString', 'Polygon', 'MultiPoint', 'MultiLineString', 'MultiPolygon', 'GeometryCollection'}, "extent": None},
        "crs": None,
        "extent": True,
        "return_value": {'type': {'Point', 'LineString', 'Polygon', 'MultiPoint', 'MultiLineString', 'MultiPolygon', 'GeometryCollection'}}
    },
    6: {
        "geometry_scan": {'type': {'Polygon', 'MultiPolygon'}, "extent": None},
        "crs": None,
        "extent": True,
        "return_value": {'type': {'Polygon', 'MultiPolygon'}}
    },
    7: {
        "geometry_scan": {'type': {'Polygon', 'MultiPolygon'}, "extent": (124277.0, 6050136.0, 1242213.0, 7110430.0)},
        "crs": None,
        "extent": True,
        "return_value": {'type': {'Polygon', 'MultiPolygon'}, "extent": (124277.0, 6050136.0, 1242213.0, 7110430.0)}
    },
    8: {
        "geometry_scan": {'type': None, "extent": None},
        "crs": None,
        "extent": True,
        "return_value": None
    },
    9: {
        "geometry_scan": {'type': {'Polygon'}, "extent": (382932.0, 6743442.0, 790134.0, 6997000.0)},
        "crs": None,
        "extent": True,
        "return_value":  {'type': {'Polygon'}, "extent": (382932.0, 6743442.0, 790134.0, 6997000.0)}
    },
    10: {
        "geometry_scan": {'type': {'Point', 'LineString', 'Polygon', 'MultiPoint', 'MultiLineString', 'MultiPolygon', 'GeometryCollection'}, "extent": (-157.97, -34.29, 35.12, 77.95)},
        "crs": None,
        "extent": True,
        "return_value": {'type': {'Point', 'LineString', 'Polygon', 'MultiPoint', 'MultiLineString', 'MultiPolygon', 'GeometryCollection'}, "extent": (-157.97, -34.29, 35.12, 77.95)}
    },
    11: {
        "geometry_scan": {'type': {'Polygon', 'MultiPolygon'}, "extent": (124277.0, 6050136.0, 1242213.0, 7110430.0)},
        "extent": True,
        "crs": 2154,
        "return_value": {'type': {'Polygon', 'MultiPolygon'},
                         "extent": (124277.0, 6050136.0, 1242213.0, 7110430.0),
                         "crs": 2154}
    },
    12: {
        "geometry_scan": {'type': {'Point', 'LineString', 'Polygon', 'MultiPoint', 'MultiLineString', 'MultiPolygon', 'GeometryCollection'}, "extent": (-157.97, -34.29, 35.12, 77.95)},
        "extent": True,
        "crs": 4326,
        "return_value": {'type': {'Point', 'LineString', 'Polygon', 'MultiPoint', 'MultiLineString', 'MultiPolygon', 'GeometryCollection'},
                         "extent": (-157.97, -34.29, 35.12, 77.95),
                         "crs": 4326}
    }
}


features_fields_type_scan_parameters = {
    0: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_integer",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    1: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_integer_list",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 4,
                "field_list_width": 12,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    2: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_real",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    3: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_real_list",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 10,
                "field_list_width": 24,
                "field_precision": 5,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    4: {
            "geolayer_or_feature_list": geolayer_attributes_only,
            "field_name_filter": "field_string",
            "try_to_force_type": False,
            "fields_index": True,
            "return_value": {
                "field_string": {
                    "values_in_list": False,
                    "values_out_list": True,
                    "field_list": False,
                    "field_type": str,
                    "field_width": 5,
                    "field_list_width": None,
                    "field_precision": 0,
                    "none_value": False,
                    "not_none_value": True,
                    "field_index": 0,
                    "field_recast": False,
                    "native_type": {str},
                    "force_type": False,
                    "str_is_always_hexadecimal": False,
                    "field_delete": False
                }
            },
        },
    5: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_string_list",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    6: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_date",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    7: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_time",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.time,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {datetime.time},
                "str_is_always_hexadecimal": None,
                "force_type": False,
                "field_delete": False
            }
        },
    },
    8: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_datetime",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    9: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_binary",
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    10: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": ["field_string_list", "field_integer"],
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": False,
                "native_type": {int},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
        },
    },
    11: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": None,
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 4,
                "field_list_width": 12,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": False,
                "native_type": {int},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 10,
                "field_list_width": 24,
                "field_precision": 5,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 6,
                "field_recast": False,
                "native_type": set(),
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": True
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 7,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.time,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": False,
                "native_type": {datetime.time},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 9,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 10,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bool,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 11,
                "field_recast": False,
                "native_type": {bool},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
        },
    },
    12: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_integer",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    13: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_integer_list",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 4,
                "field_list_width": 12,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    14: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_real",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {float},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    15: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_real_list",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 10,
                "field_list_width": 24,
                "field_precision": 5,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {float},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    16: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_string",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    17: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_string_list",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    18: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_date",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    19: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_time",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.time,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {datetime.time},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    20: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_datetime",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    21: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": "field_binary",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    22: {
        "geolayer_or_feature_list": geolayer_attributes_only,
        "field_name_filter": None,
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 4,
                "field_list_width": 12,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": True,
                "native_type": {float},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 10,
                "field_list_width": 24,
                "field_precision": 5,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": False,
                "native_type": {float},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 6,
                "field_recast": False,
                "native_type": set(),
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": True
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 7,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.time,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": False,
                "native_type": {datetime.time},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 9,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 10,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bool,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 11,
                "field_recast": False,
                "native_type": {bool},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
        },
    },
    23: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_integer",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {float},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    24: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_integer_list",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 12,
                "field_list_width": 13,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str, int, float},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    25: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_real",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 7,
                "field_list_width": None,
                "field_precision": 4,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    26: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_real_list",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 19,
                "field_list_width": 20,
                "field_precision": 4,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    27: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_string",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str, datetime.datetime},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    28: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_string_list",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 16,
                "field_list_width": 16,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    29: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_date",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            }
        },
    },
    30: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_time",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str, datetime.time},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            }
        },
    },
    31: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_datetime",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "str_is_always_hexadecimal": None,
                "force_type": True,
                "field_delete": False
            }
        },
    },
    32: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_binary",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": True,
                "str_is_always_hexadecimal": True,
                "field_delete": False
            }
        },
    },
    33: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": "field_boolean",
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bool,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {bool, int},
                "str_is_always_hexadecimal": None,
                "force_type": True,
                "field_delete": False
            }
        },
    },
    34: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": None,
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {float},
                "str_is_always_hexadecimal": None,
                "force_type": True,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 12,
                "field_list_width": 13,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": True,
                "native_type": {str, int, float},
                "str_is_always_hexadecimal": False,
                "force_type": True,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 7,
                "field_list_width": None,
                "field_precision": 4,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": True,
                "native_type": {str, int},
                "str_is_always_hexadecimal": False,
                "force_type": True,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 19,
                "field_list_width": 20,
                "field_precision": 4,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": True,
                "native_type": {str, int},
                "str_is_always_hexadecimal": False,
                "force_type": True,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": True,
                "native_type": {str, datetime.datetime},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {datetime.date},
                "str_is_always_hexadecimal": None,
                "force_type": True,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 6,
                "field_recast": True,
                "native_type": {str, datetime.time},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 7,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": True,
                "str_is_always_hexadecimal": True,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bool,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": True,
                "native_type": {bool, int},
                "str_is_always_hexadecimal": None,
                "force_type": True,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 9,
                "field_recast": False,
                "native_type": set(),
                "str_is_always_hexadecimal": None,
                "force_type": True,
                "field_delete": True
            },
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 16,
                "field_list_width": 16,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 10,
                "field_recast": True,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 11,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "str_is_always_hexadecimal": None,
                "force_type": True,
                "field_delete": False
            },

        },
    },
    35: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": None,
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {float},
                "str_is_always_hexadecimal": None,
                "force_type": False,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 12,
                "field_list_width": 13,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": True,
                "native_type": {str, int, float},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 7,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 19,
                "field_list_width": 6,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": True,
                "native_type": {str, datetime.datetime},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {datetime.date},
                "str_is_always_hexadecimal": None,
                "force_type": False,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 6,
                "field_recast": True,
                "native_type": {str, datetime.time},
                "str_is_always_hexadecimal": False,
                "force_type": False,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 7,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": True,
                "native_type": {bool, int},
                "str_is_always_hexadecimal": None,
                "force_type": False,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 9,
                "field_recast": False,
                "native_type": {str},
                "str_is_always_hexadecimal": False,
                "force_type": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 16,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 10,
                "field_recast": False,
                "native_type": {str},
                "str_is_always_hexadecimal": False,
                "force_type": False,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 11,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "str_is_always_hexadecimal": None,
                "force_type": False,
                "field_delete": False
            },
        },
    },
    36: {
        "geolayer_or_feature_list": geolayer_attributes_to_force_only,
        "field_name_filter": None,
        "try_to_force_type": False,
        "fields_index": False,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {float},
                "str_is_always_hexadecimal": None,
                "force_type": False,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 12,
                "field_list_width": 13,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int, float},
                "str_is_always_hexadecimal": False,
                "force_type": False,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 7,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 19,
                "field_list_width": 6,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, datetime.datetime},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, datetime.time},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {bool, int},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 16,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
        },
    },
    37: {
        "geolayer_or_feature_list": feature_list_attribute_only,
        "field_name_filter": None,
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 4,
                "field_list_width": 12,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": True,
                "native_type": {float},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 10,
                "field_list_width": 24,
                "field_precision": 5,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": False,
                "native_type": {float},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 6,
                "field_recast": False,
                "native_type": set(),
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": True
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 7,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.time,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": False,
                "native_type": {datetime.time},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 9,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 10,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bool,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 11,
                "field_recast": False,
                "native_type": {bool},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
        },
    },
    38: {
        "geolayer_or_feature_list": feature_list_structure_alpha,
        "field_name_filter": None,
        "try_to_force_type": False,
        "fields_index": False,
        "return_value": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 12,
                "field_list_width": 13,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int, float},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 7,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 19,
                "field_list_width": 6,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, datetime.datetime},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, datetime.time},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {bool, int},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 16,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False
            },
        },
    },
    39: {
        "geolayer_or_feature_list": feature_list_bytes_attributes,
        "field_name_filter": None,
        "try_to_force_type": False,
        "fields_index": True,
        "return_value": {
            "field_bytes": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 1647,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": False,
                "str_is_always_hexadecimal": None,
                "field_delete": False,
                },
            "field_hexa_a": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 1116,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": True,
                "field_delete": False,
                },
            "field_hexa_b": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 1116,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False,
                },
            "field_bytes_hexa_a": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 1647,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": False,
                "str_is_always_hexadecimal": True,
                "field_delete": False,
                },
            "field_bytes_hexa_b": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 1116,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": True,
                "native_type": {bytes, str},
                "force_type": False,
                "str_is_always_hexadecimal": False,
                "field_delete": False,
                },
        },
    },
    40: {
        "geolayer_or_feature_list": feature_list_bytes_attributes,
        "field_name_filter": None,
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "field_bytes": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 1647,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": True,
                "str_is_always_hexadecimal": None,
                "field_delete": False,
            },
            "field_hexa_a": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 1116,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": True,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": True,
                "field_delete": False,
            },
            "field_hexa_b": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 1116,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False,
            },
            "field_bytes_hexa_a": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 1647,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": True,
                "str_is_always_hexadecimal": True,
                "field_delete": False,
            },
            "field_bytes_hexa_b": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 1116,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": True,
                "native_type": {bytes, str},
                "force_type": True,
                "str_is_always_hexadecimal": False,
                "field_delete": False,
            },
        }
    },
    41: {
        "geolayer_or_feature_list": feature_list_data_and_geometry,
        "field_name_filter": ['CODE_DEPT'],
        "try_to_force_type": True,
        "fields_index": True,
        "return_value": {
            "CODE_DEPT": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 2,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str},
                "force_type": True,
                "str_is_always_hexadecimal": True,
                "field_delete": False,
            },
        }
    }
}

update_field_index_parameters = {
    0: {
        "fields_metadata": geolayer_data_fields_metadata,
        "field_name": "NOM_DEPT",
        "new_index": 0,
        "return_value": {
            'NOM_DEPT': {'type': 'String', 'width': 10, 'index': 0},
            'CODE_DEPT': {'type': 'String', 'width': 2, 'index': 1},
        }
    },
    1: {
        "fields_metadata": geolayer_data_fields_metadata,
        "field_name": "CODE_DEPT",
        "new_index": 1,
        "return_value": {
            'NOM_DEPT': {'type': 'String', 'width': 10, 'index': 0},
            'CODE_DEPT': {'type': 'String', 'width': 2, 'index': 1},
        }
    },
    2: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_integer",
        "new_index": 10,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 10},
            'field_integer_list': {'type': 'IntegerList', 'index': 0},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 1},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 2},
            'field_string': {'type': 'String', 'width': 5, 'index': 3},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 7},
            'field_binary': {'type': 'Binary', 'index': 8},
            'field_boolean': {'type': 'Boolean', 'index': 9}
        }
    },
    3: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_date",
        "new_index": 10,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 4},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 10},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 7},
            'field_binary': {'type': 'Binary', 'index': 8},
            'field_boolean': {'type': 'Boolean', 'index': 9}
        }
    },
    4: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 0,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 1},
            'field_integer_list': {'type': 'IntegerList', 'index': 2},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 3},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
            'field_string': {'type': 'String', 'width': 5, 'index': 0},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    5: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 1,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 2},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 3},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
            'field_string': {'type': 'String', 'width': 5, 'index': 1},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    6: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 2,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 3},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
            'field_string': {'type': 'String', 'width': 5, 'index': 2},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    7: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 3,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
            'field_string': {'type': 'String', 'width': 5, 'index': 3},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    8: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 4,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 4},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    9: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 5,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 5},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    10: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 6,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 6},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    11: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 7,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 7},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    12: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 8,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 8},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 7},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    13: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 9,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 9},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 7},
            'field_binary': {'type': 'Binary', 'index': 8},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    14: {
        "fields_metadata": geolayer_attributes_only_fields_metadata,
        "field_name": "field_string",
        "new_index": 10,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 10},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 7},
            'field_binary': {'type': 'Binary', 'index': 8},
            'field_boolean': {'type': 'Boolean', 'index': 9}
        }
    },
    15: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 0,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 1},
            'field_integer_list': {'type': 'IntegerList', 'index': 2},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 3},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
            'field_string': {'type': 'String', 'width': 5, 'index': 0},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    16: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 1,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 2},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 3},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
            'field_string': {'type': 'String', 'width': 5, 'index': 1},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    17: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 2,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 3},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
            'field_string': {'type': 'String', 'width': 5, 'index': 2},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    18: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 3,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
            'field_string': {'type': 'String', 'width': 5, 'index': 3},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    19: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 4,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 4},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    20: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 5,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 5},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    21: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 6,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 6},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    22: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 7,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 7},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    23: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 8,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 8},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 7},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    24: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 9,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 9},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 7},
            'field_binary': {'type': 'Binary', 'index': 8},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        }
    },
    25: {
        "fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "field_name": "field_string",
        "new_index": 10,
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 10},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 4},
            'field_date': {'type': 'Date', 'index': 5},
            'field_time': {'type': 'Time', 'index': 6},
            'field_datetime': {'type': 'DateTime', 'index': 7},
            'field_binary': {'type': 'Binary', 'index': 8},
            'field_boolean': {'type': 'Boolean', 'index': 9}
        }
    },
}

reorder_metadata_field_index_after_field_drop_parameters = {
    0: {
        "fields_metadata": {
            'NOM_DEPT': {'type': 'String', 'width': 10, 'index': 1}
        },
        "reorder_field_index": 0,
        "return_value": {'NOM_DEPT': {'type': 'String', 'width': 10, 'index': 0}}
    },
    1: {
        "fields_metadata": {'CODE_DEPT': {'type': 'String', 'width': 2, 'index': 0}},
        "reorder_field_index": 1,
        "return_value": {'CODE_DEPT': {'type': 'String', 'width': 2, 'index': 0}}
    },
    2: {
        "fields_metadata": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        },
        "reorder_field_index": [4, 5],
        "return_value": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_date': {'type': 'Date', 'index': 4},
            'field_time': {'type': 'Time', 'index': 5},
            'field_datetime': {'type': 'DateTime', 'index': 6},
            'field_binary': {'type': 'Binary', 'index': 7},
            'field_boolean': {'type': 'Boolean', 'index': 8}
        }
    },
    3: {
        "fields_metadata": {
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 4},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
            'field_datetime': {'type': 'DateTime', 'index': 8},
            'field_binary': {'type': 'Binary', 'index': 9},
            'field_boolean': {'type': 'Boolean', 'index': 10}
        },
        "reorder_field_index": [0, 1],
        "return_value": {
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 0},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 1},
            'field_string': {'type': 'String', 'width': 5, 'index': 2},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 3},
            'field_date': {'type': 'Date', 'index': 4},
            'field_time': {'type': 'Time', 'index': 5},
            'field_datetime': {'type': 'DateTime', 'index': 6},
            'field_binary': {'type': 'Binary', 'index': 7},
            'field_boolean': {'type': 'Boolean', 'index': 8}
        }
    },
    4: {
        "fields_metadata": {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 4},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7}
        },
        "reorder_field_index": [8, 9, 10],
        "return_value":  {
            'field_integer': {'type': 'Integer', 'index': 0},
            'field_integer_list': {'type': 'IntegerList', 'index': 1},
            'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
            'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
            'field_string': {'type': 'String', 'width': 5, 'index': 4},
            'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
            'field_date': {'type': 'Date', 'index': 6},
            'field_time': {'type': 'Time', 'index': 7},
        }
    },
}

fields_scan_to_fields_metadata_parameters = {
    0: {
        "fields_scan": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 12,
                "field_list_width": 13,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": True,
                "native_type": {str, int, float},
                "force_type": False,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 7,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 19,
                "field_list_width": 6,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": True,
                "native_type": {str, datetime.datetime},
                "force_type": False,
                "field_delete": False
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": False,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 6,
                "field_recast": True,
                "native_type": {str, datetime.time},
                "force_type": False,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 7,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": False,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": True,
                "native_type": {bool, int},
                "force_type": False,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 9,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 16,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 10,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_index": 11,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": False,
                "field_delete": False
            },
        },
        "return_value": {
            "field_integer": {"type": "Real", "width": 6, "precision": 0, "index": 0},
            "field_integer_list": {"type": "String", "width": 13, "index": 1},
            "field_real": {"type": "String", "width": 7, "index": 2},
            "field_real_list": {"type": "String", "width": 19, "index": 3},
            "field_string": {"type": "String", "width": 26, "index": 4},
            "field_date": {"type": "Date", "index": 5},
            "field_time": {"type": "String", "width": 15, "index": 6},
            "field_binary": {"type": "String", "width": 201, "index": 7},
            "field_boolean": {"type": "String", "width": 5, "index": 8},
            "field_none": {"type": "String", "width": 4, "index": 9},
            "field_string_list": {"type": "String", "width": 16, "index": 10},
            "field_datetime": {"type": "DateTime", "index": 11},
        },
    },
    1: {
        "fields_scan": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 12,
                "field_list_width": 13,
                "field_precision": 0,
                "none_value": False,
                "field_recast": True,
                "native_type": {str, int, float},
                "force_type": False,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 7,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 19,
                "field_list_width": 6,
                "field_precision": 0,
                "none_value": False,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "field_recast": True,
                "native_type": {str, datetime.datetime},
                "force_type": False,
                "field_delete": False
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": False,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "field_recast": True,
                "native_type": {str, datetime.time},
                "force_type": False,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": False,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "field_recast": True,
                "native_type": {bool, int},
                "force_type": False,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 16,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": False,
                "field_delete": False
            },
        },
        "return_value": {
            "field_integer": {"type": "Real", "width": 6, "precision": 0},
            "field_integer_list": {"type": "String", "width": 13},
            "field_real": {"type": "String", "width": 7},
            "field_real_list": {"type": "String", "width": 19},
            "field_string": {"type": "String", "width": 26},
            "field_date": {"type": "Date"},
            "field_time": {"type": "String", "width": 15},
            "field_binary": {"type": "String", "width": 201},
            "field_boolean": {"type": "String", "width": 5},
            "field_none": {"type": "String", "width": 4},
            "field_string_list": {"type": "String", "width": 16},
            "field_datetime": {"type": "DateTime"},
        },
    },
    2: {
        "fields_scan": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 4,
                "field_list_width": 12,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": True,
                "native_type": {float},
                "force_type": True,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 10,
                "field_list_width": 24,
                "field_precision": 5,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": False,
                "native_type": {float},
                "force_type": True,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 6,
                "field_recast": False,
                "native_type": set(),
                "force_type": True,
                "field_delete": True
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 7,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": True,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.time,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": False,
                "native_type": {datetime.time},
                "force_type": True,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 9,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": True,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 10,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": True,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bool,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 11,
                "field_recast": False,
                "native_type": {bool},
                "force_type": True,
                "field_delete": False
            },
        },
        "return_value": {
            "field_integer": {"type": "Integer", "index": 0},
            "field_integer_list": {"type": "IntegerList", "index": 1},
            "field_real": {"type": "Integer", "index": 2},
            "field_real_list": {"type": "RealList", "width": 10, "precision": 5, "index": 3},
            "field_string": {"type": "String", "width": 5, "index": 4},
            "field_string_list": {"type": "StringList", "width": 8, "index": 5},
            "field_date": {"type": "Date", "index": 6},
            "field_time": {"type": "Time", "index": 7},
            "field_datetime": {"type": "DateTime", "index": 8},
            "field_binary": {"type": "Binary", "index": 9},
            "field_boolean":  {"type": "Boolean", "index": 10}
        }
    },
    3: {
        "fields_scan": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": False,
                "native_type": {int},
                "force_type": False,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 4,
                "field_list_width": 12,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": False,
                "native_type": {int},
                "force_type": False,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 10,
                "field_list_width": 24,
                "field_precision": 5,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 6,
                "field_recast": False,
                "native_type": set(),
                "force_type": False,
                "field_delete": True
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 7,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": False,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.time,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": False,
                "native_type": {datetime.time},
                "force_type": False,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 9,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": False,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 10,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": False,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bool,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 11,
                "field_recast": False,
                "native_type": {bool},
                "force_type": False,
                "field_delete": False
            },
        },
        "return_value": {
            "field_integer": {"type": "Integer", "index": 0},
            "field_integer_list": {"type": "IntegerList", "index": 1},
            "field_real": {"type": "Real", "width": 6, "precision": 0, "index": 2},
            "field_real_list": {"type": "RealList", "width": 10, "precision": 5, "index": 3},
            "field_string": {"type": "String", "width": 5, "index": 4},
            "field_string_list": {"type": "StringList", "width": 8, "index": 5},
            "field_date": {"type": "Date", "index": 6},
            "field_time": {"type": "Time", "index": 7},
            "field_datetime": {"type": "DateTime", "index": 8},
            "field_binary": {"type": "Binary", "index": 9},
            "field_boolean":  {"type": "Boolean", "index": 10}
        }
    },
    4: {
        "fields_scan": {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {float},
                "force_type": False,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 12,
                "field_list_width": 13,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int, float},
                "force_type": False,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 7,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 19,
                "field_list_width": 6,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, int},
                "force_type": False,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, datetime.datetime},
                "force_type": False,
                "field_delete": False
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": False,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, datetime.time},
                "force_type": False,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": False,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_recast": True,
                "native_type": {bool, int},
                "force_type": False,
                "field_delete": False
            },
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 16,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {str},
                "force_type": False,
                "field_delete": False
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": True,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": False,
                "field_delete": False
            },
        },
        "return_value": {
            "field_integer": {"type": "Real", "width": 6, "precision": 0},
            "field_integer_list": {"type": "String", "width": 13},
            "field_real": {"type": "String", "width": 7, },
            "field_real_list": {"type": 'String', "width": 19},
            "field_string": {"type": "String", "width": 26},
            "field_date": {"type": "Date"},
            "field_time": {"type": "String", "width": 15},
            "field_binary": {"type": "String", "width": 201},
            "field_boolean":  {"type": "String", "width": 5},
            "field_none": {"type": "String", "width": 4},
            "field_string_list": {"type": "String", "width": 16},
            "field_datetime": {"type": "DateTime"},
        }
    },
    5: {
        "fields_scan": {
            "field_none": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 0,
                "field_recast": False,
                "native_type": set(),
                "force_type": True,
                "field_delete": True
            },
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 3,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 1,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "field_delete": False
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": int,
                "field_width": 4,
                "field_list_width": 12,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 2,
                "field_recast": False,
                "native_type": {int},
                "force_type": True,
                "field_delete": False
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": int,
                "field_width": 6,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 3,
                "field_recast": True,
                "native_type": {float},
                "force_type": True,
                "field_delete": False
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": float,
                "field_width": 10,
                "field_list_width": 24,
                "field_precision": 5,
                "none_value": False,
                "not_none_value": True,
                "field_index": 4,
                "field_recast": False,
                "native_type": {float},
                "force_type": True,
                "field_delete": False
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "field_width": 5,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 5,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "field_delete": False
            },
            "field_string_list": {
                "values_in_list": True,
                "values_out_list": False,
                "field_list": True,
                "field_type": str,
                "field_width": 8,
                "field_list_width": 23,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 6,
                "field_recast": False,
                "native_type": {str},
                "force_type": True,
                "field_delete": False
            },
            "field_none_1": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 7,
                "field_recast": False,
                "native_type": set(),
                "force_type": True,
                "field_delete": True
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "field_width": 10,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 8,
                "field_recast": False,
                "native_type": {datetime.date},
                "force_type": True,
                "field_delete": False
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.time,
                "field_width": 15,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 9,
                "field_recast": False,
                "native_type": {datetime.time},
                "force_type": True,
                "field_delete": False
            },
            "field_none_2": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": None,
                "field_width": 0,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": True,
                "not_none_value": False,
                "field_index": 10,
                "field_recast": False,
                "native_type": set(),
                "force_type": True,
                "field_delete": True
            },
            "field_none_3": {
                            "values_in_list": False,
                            "values_out_list": True,
                            "field_list": False,
                            "field_type": None,
                            "field_width": 0,
                            "field_list_width": None,
                            "field_precision": 0,
                            "none_value": True,
                            "not_none_value": False,
                            "field_index": 11,
                            "field_recast": False,
                            "native_type": set(),
                            "force_type": True,
                            "field_delete": True
                        },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "field_width": 26,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 12,
                "field_recast": False,
                "native_type": {datetime.datetime},
                "force_type": True,
                "field_delete": False
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 13,
                "field_recast": False,
                "native_type": {bytes},
                "force_type": True,
                "field_delete": False
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bool,
                "field_width": 4,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 14,
                "field_recast": False,
                "native_type": {bool},
                "force_type": True,
                "field_delete": False
            },
            "field_none_4": {
                            "values_in_list": False,
                            "values_out_list": True,
                            "field_list": False,
                            "field_type": None,
                            "field_width": 0,
                            "field_list_width": None,
                            "field_precision": 0,
                            "none_value": True,
                            "not_none_value": False,
                            "field_index": 15,
                            "field_recast": False,
                            "native_type": set(),
                            "force_type": True,
                            "field_delete": True
                        },
        },
        "return_value": {
            "field_integer": {"type": "Integer", "index": 0},
            "field_integer_list": {"type": "IntegerList", "index": 1},
            "field_real": {"type": "Integer", "index": 2},
            "field_real_list": {"type": "RealList", "width": 10, "precision": 5, "index": 3},
            "field_string": {"type": "String", "width": 5, "index": 4},
            "field_string_list": {"type": "StringList", "width": 8, "index": 5},
            "field_date": {"type": "Date", "index": 6},
            "field_time": {"type": "Time", "index": 7},
            "field_datetime": {"type": "DateTime", "index": 8},
            "field_binary": {"type": "Binary", "index": 9},
            "field_boolean":  {"type": "Boolean", "index": 10}
        }
    },
    6: {
        "fields_scan": {
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": bytes,
                "field_width": 201,
                "field_list_width": None,
                "field_precision": 0,
                "none_value": False,
                "not_none_value": True,
                "field_index": 0,
                "field_recast": True,
                "native_type": {str, bytes},
                "force_type": True,
                "str_is_always_hexadecimal": True,
                "field_delete": False
            }
        },
        "return_value": {
            "field_binary": {"type": "Binary", 'index': 0}
        }
    }
}

feature_list_to_geolayer_parameters = {
    0: {
        "feature_list": feature_list_structure_alpha,
        "geolayer_name": 'new_geolayer',
        "field_name_filter": None,
        "force_field_conversion": False,
        "bbox_extent": False,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 0},
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 1},
                    'field_real': {'type': 'String', 'width': 7, 'index': 2},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 3},
                    'field_string': {'type': 'String', 'width': 26, 'index': 4},
                    'field_date': {'type': 'Date', 'index': 5},
                    'field_time': {'type': 'String', 'width': 15, 'index': 6},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 7},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 8},
                    'field_none': {'type': 'String', 'width': 4, 'index': 9},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 10},
                    'field_datetime': {'type': 'DateTime', 'index': 11}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer": 586.,
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_string": None,
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                        "field_none": None
                    },
                },
                1: {
                    "attributes": {
                        "field_integer": 1466.,
                        "field_integer_list": "[987, 2345.0]", #  good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "salut",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999),
                        "field_binary": b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'.hex(),
                        "field_boolean": "False",
                        "field_none": None
                    }
                },
                2: {
                    "attributes": {
                        "field_integer": 149.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "2020-03-31 11:22:10.000999",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999),
                        "field_binary": '000000000140eff36b0a3d70a440bde68b020c49ba',
                        "field_boolean": "1",
                        "field_none": 'NULL'
                    }
                }
            }
        }
    },
    1: {
        "feature_list": feature_list_structure_alpha,
        "geolayer_name": 'new_geolayer',
        "field_name_filter": None,
        "force_field_conversion": True,
        "bbox_extent": False,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer': {'type': 'Integer', 'index': 0, },
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 7, 'precision': 4, 'index': 2, },
                    'field_real_list': {'type': 'RealList', 'width': 19, 'precision': 4, 'index': 3},
                    'field_string': {'type': 'String', 'width': 26, 'index': 4},
                    'field_date': {'type': 'Date', 'index': 5},
                    'field_time': {'type': 'String', 'width': 15, 'index': 6},
                    'field_binary': {'type': 'Binary', 'index': 7},
                    'field_boolean': {'type': 'Boolean', 'index': 8},
                    'field_string_list': {'type': 'StringList', 'width': 16, 'index': 9},
                    'field_datetime': {'type': 'DateTime', 'index': 10},
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer": 586,
                        "field_integer_list": [5879, 8557],
                        "field_real": 8789.98,
                        "field_real_list": [89798.3654, 8757.],
                        "field_string": None,
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                        "field_boolean": True,
                    },
                },
                1: {
                    "attributes": {
                        "field_integer": 1466,
                        "field_integer_list": [987, 2345],
                        "field_real": 8789.,
                        "field_real_list": [2., 5.],
                        "field_string": "salut",
                        "field_string_list": ['hi', 'mister'],
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999),
                        "field_binary": b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba',
                        "field_boolean": False,
                    }
                },
                2: {
                    "attributes": {
                        "field_integer": 149,
                        "field_integer_list": [987, 2345],
                        "field_real": 8789.,
                        "field_real_list": [2, 5],
                        "field_string": "2020-03-31 11:22:10.000999",
                        "field_string_list": ['hi', 'mister'],
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999),
                        "field_binary": b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba',
                        "field_boolean": True,
                    }
                }
            }
        }
    },
    2: {
        "feature_list": feature_list_attribute_only,
        "geolayer_name": 'attributes_only',
        "field_name_filter": None,
        "force_field_conversion": False,
        "bbox_extent": False,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": "attributes_only",
                "fields": {
                    'field_binary': {'index': 9, 'type': 'Binary'},
                    'field_boolean': {'index': 10, 'type': 'Boolean'},
                    'field_date': {'index': 6, 'type': 'Date'},
                    'field_datetime': {'index': 8, 'type': 'DateTime'},
                    'field_integer': {'index': 0, 'type': 'Integer'},
                    'field_integer_list': {'index': 1, 'type': 'IntegerList'},
                    'field_real': {'index': 2, 'precision': 0, 'type': 'Real', 'width': 6},
                    'field_real_list': {'index': 3, 'precision': 5, 'type': 'RealList', 'width': 10},
                    'field_string': {'index': 4, 'type': 'String', 'width': 5},
                    'field_string_list': {'index': 5, 'type': 'StringList', 'width': 8},
                    'field_time': {'index': 7, 'type': 'Time'}
                }
            },
            "features": {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    3: {
        "feature_list": feature_list_attribute_only,
        "geolayer_name": 'attributes_only',
        "field_name_filter": None,
        "force_field_conversion": True,
        "bbox_extent": False,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": "attributes_only",
                "fields": {
                    'field_binary': {'index': 9, 'type': 'Binary'},
                    'field_boolean': {'index': 10, 'type': 'Boolean'},
                    'field_date': {'index': 6, 'type': 'Date'},
                    'field_datetime': {'index': 8, 'type': 'DateTime'},
                    'field_integer': {'index': 0, 'type': 'Integer'},
                    'field_integer_list': {'index': 1, 'type': 'IntegerList'},
                    'field_real': {'index': 2, 'type': 'Integer'},
                    'field_real_list': {'index': 3, 'precision': 5, 'type': 'RealList', 'width': 10},
                    'field_string': {'index': 4, 'type': 'String', 'width': 5},
                    'field_string_list': {'index': 5, 'type': 'StringList', 'width': 8},
                    'field_time': {'index': 7, 'type': 'Time'}
                }
            },
            "features": {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    4: {
        "feature_list": feature_list_geometry_only,
        "geolayer_name": 'geometry_only',
        "field_name_filter": None,
        "force_field_conversion": False,
        "bbox_extent": False,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": "geometry_only",
                "geometry_ref": {
                    "type": {"Polygon", "MultiPolygon"}
                },
            },
            "features": {
                0: feature_list_geometry_only[0],
                1: feature_list_geometry_only[1],
                2: feature_list_geometry_only[2],
                3: feature_list_geometry_only[3],
            }
        }
    },
    5: {
        "feature_list": feature_list_geometry_only,
        "geolayer_name": 'geometry_only',
        "field_name_filter": None,
        "force_field_conversion": False,
        "bbox_extent": True,
        "crs": 2154,
        "return_value": {
            "metadata": {
                "name": "geometry_only",
                "geometry_ref": {
                    "type": {"Polygon", "MultiPolygon"},
                    "crs": 2154,
                    "extent": (202166.0, 6704696.0, 790134.0, 6997000.0),
                },
            },
            "features": {
                0: feature_list_geometry_only[0],
                1: feature_list_geometry_only[1],
                2: feature_list_geometry_only[2],
                3: feature_list_geometry_only[3],
            }
        }
    },
    6: {
        "feature_list": feature_list_geometry_only_with_all_geometries,
        "geolayer_name": 'all_geometries',
        "field_name_filter": None,
        "force_field_conversion": False,
        "bbox_extent": False,
        "crs": 4326,
        "return_value": {
            "metadata": {
                "name": 'all_geometries',
                "geometry_ref": {
                    "type": {
                        'Point',
                        'LineString',
                        'Polygon',
                        'MultiPoint',
                        'MultiLineString',
                        'MultiPolygon',
                        'GeometryCollection'
                    },
                    "crs": 4326
                }
            },
            "features": {                0: feature_geometry_only_point,
                1: feature_geometry_only_point_empty,
                2: feature_geometry_only_linestring,
                3: feature_geometry_only_linestring_empty,
                4: feature_geometry_only_polygon,
                5: feature_geometry_only_polygon_empty,
                6: feature_geometry_only_multipoint,
                7: feature_geometry_only_multipoint_empty,
                8: feature_geometry_only_multilinestring,
                9: feature_geometry_only_multilinestring_empty,
                10: feature_geometry_only_multipolygon,
                11: feature_geometry_only_multipolygon_empty,
                12: feature_geometry_only_collection,
                13: feature_geometry_only_collection_empty,
                14: feature_geometry_only_collection_with_empty_geometries,
            }
        }
    },
    7: {
        "feature_list": feature_list_geometry_only_with_all_geometries,
        "geolayer_name": 'all_geometries',
        "field_name_filter": 'foo',
        "force_field_conversion": True,
        "bbox_extent": True,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "crs": 4326,
        "return_value": {
            "metadata": {
                "name": 'all_geometries',
                "geometry_ref": {
                    "type": {
                        'Point',
                        'LineString',
                        'Polygon',
                        'MultiPoint',
                        'MultiLineString',
                        'MultiPolygon',
                        'GeometryCollection'
                    },
                    "extent": (-157.97, -34.29, 35.12, 77.95),
                    "crs": 4326
                }
            },
            "features": {
                0: {"geometry": {"type": "Point", "coordinates": point_coordinates, 'bbox': (-115.81, 37.24, -115.81, 37.24)}},
                1: feature_geometry_only_point_empty,
                2: {"geometry": {"type": "LineString", "coordinates": linestring_coordinates, 'bbox': (8.919, 44.4074, 8.923, 44.4075)}},
                3: feature_geometry_only_linestring_empty,
                4: {"geometry": {"type": "Polygon", "coordinates": polygon_coordinates, 'bbox': (-120.43, -20.28, 23.194, 57.322)}},
                5: feature_geometry_only_polygon_empty,
                6: {"geometry": {"type": "MultiPoint", "coordinates": multipoint_coordinates, 'bbox': (-157.97, 19.61, -155.52, 21.46)}},
                7: feature_geometry_only_multipoint_empty,
                8: {"geometry": {"type": "MultiLineString", "coordinates": multilinestring_coordinates, 'bbox': (-130.95, -34.25, 23.15, 77.95)}},
                9: feature_geometry_only_multilinestring_empty,
                10: {"geometry": {"type": "MultiPolygon", "coordinates": multipolygon_coordinates, 'bbox': (-130.91, -34.29, 35.12, 77.91)}},
                11: feature_geometry_only_multipolygon_empty,
                12: {"geometry": {'type': 'GeometryCollection', 'geometries': [{'type': 'Point', 'coordinates': [-115.81, 37.24], 'bbox': (-115.81, 37.24, -115.81, 37.24)}, {'type': 'LineString', 'coordinates': [[8.919, 44.4074], [8.923, 44.4075]], 'bbox': (8.919, 44.4074, 8.923, 44.4075)}, {'type': 'Polygon', 'coordinates': [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]], 'bbox': (-120.43, -20.28, 23.194, 57.322)}, {'type': 'MultiPoint', 'coordinates': [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]], 'bbox': (-157.97, 19.61, -155.52, 21.46)}, {'type': 'MultiLineString', 'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]], 'bbox': (-130.95, -34.25, 23.15, 77.95)}, {'type': 'MultiPolygon', 'coordinates': [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]], 'bbox': (-130.91, -34.29, 35.12, 77.91)}], 'bbox': (-157.97, -34.29, 35.12, 77.95)}},
                13: feature_geometry_only_collection_empty,
                14: {"geometry": {'type': 'GeometryCollection', 'geometries': [{'type': 'Point', 'coordinates': []}, {'type': 'LineString', 'coordinates': [[8.919, 44.4074], [8.923, 44.4075]], 'bbox': (8.919, 44.4074, 8.923, 44.4075)}, {'type': 'Polygon', 'coordinates': [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]], 'bbox': (-120.43, -20.28, 23.194, 57.322)}, {'type': 'MultiPoint', 'coordinates': []}, {'type': 'MultiLineString', 'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]], 'bbox': (-130.95, -34.25, 23.15, 77.95)}, {'type': 'MultiPolygon', 'coordinates': []}], 'bbox': (-130.95, -34.25, 23.194, 77.95)}},
            }
        }
    },
    8: {
        "feature_list": feature_list_geometry_only_with_all_geometries,
        "geolayer_name": 'all_geometries',
        "field_name_filter": 'foo',
        "force_field_conversion": True,
        "bbox_extent": False,
        "crs": 4326,
        "return_value": {
            "metadata": {
                "name": 'all_geometries',
                "geometry_ref": {
                    "type": {
                        'Point',
                        'LineString',
                        'Polygon',
                        'MultiPoint',
                        'MultiLineString',
                        'MultiPolygon',
                        'GeometryCollection'
                    },
                    "crs": 4326
                }
            },
            "features": {
                0: feature_geometry_only_point,
                1: feature_geometry_only_point_empty,
                2: feature_geometry_only_linestring,
                3: feature_geometry_only_linestring_empty,
                4: feature_geometry_only_polygon,
                5: feature_geometry_only_polygon_empty,
                6: feature_geometry_only_multipoint,
                7: feature_geometry_only_multipoint_empty,
                8: feature_geometry_only_multilinestring,
                9: feature_geometry_only_multilinestring_empty,
                10: feature_geometry_only_multipolygon,
                11: feature_geometry_only_multipolygon_empty,
                12: feature_geometry_only_collection,
                13: feature_geometry_only_collection_empty,
                14: feature_geometry_only_collection_with_empty_geometries,
            }
        }
    },
    9: {
        "feature_list": feature_list_data_and_geometry,
        "geolayer_name": 'data_and_geometries',
        "field_name_filter": None,
        "force_field_conversion": False,
        "bbox_extent": False,
        "crs": 2154,
        "return_value": feature_list_data_and_geometry_geolayer
    },
    10: {
        "feature_list": feature_list_data_and_geometry,
        "geolayer_name": 'data_and_geometries',
        "field_name_filter": None,
        "force_field_conversion": True,
        "bbox_extent": True,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": 'data_and_geometries',
                "fields": {
                    "CODE_DEPT": {"type": "Integer", "index": 0},
                    "NOM_DEPT": {"type": "String", "width": 10, "index": 1}
                },
                "geometry_ref": {
                    "type": {
                        'Polygon',
                        'MultiPolygon'
                    },
                    "extent": (202166.0, 6704696.0, 790134.0, 6997000.0),
                }
            },
            "features": {
                0: {
            "geometry": {
                "type": "Polygon",
                "bbox": (382932.0, 6743442.0, 474394.0, 6833996.0),
                "coordinates": [
                    [
                        [399495.0, 6830885.0],
                        [398130.0, 6822559.0],
                        [400321.0, 6810723.0],
                        [395852.0, 6803336.0],
                        [398626.0, 6784333.0],
                        [400465.0, 6781914.0],
                        [400197.0, 6773697.0],
                        [394099.0, 6773357.0],
                        [390140.0, 6770978.0],
                        [386941.0, 6760260.0],
                        [382932.0, 6754022.0],
                        [389872.0, 6749698.0],
                        [393110.0, 6750366.0],
                        [402067.0, 6747685.0],
                        [404251.0, 6751414.0],
                        [412442.0, 6746090.0],
                        [419671.0, 6744167.0],
                        [429458.0, 6743442.0],
                        [440863.0, 6746201.0],
                        [446732.0, 6745443.0],
                        [446459.0, 6750432.0],
                        [442128.0, 6753611.0],
                        [448124.0, 6758669.0],
                        [447308.0, 6764356.0],
                        [455060.0, 6767070.0],
                        [451057.0, 6776681.0],
                        [459373.0, 6778102.0],
                        [460615.0, 6783387.0],
                        [458409.0, 6789055.0],
                        [466280.0, 6794064.0],
                        [465298.0, 6799724.0],
                        [467628.0, 6811401.0],
                        [473893.0, 6813452.0],
                        [474394.0, 6821359.0],
                        [467262.0, 6822174.0],
                        [466087.0, 6830999.0],
                        [463434.0, 6833996.0],
                        [457920.0, 6827997.0],
                        [451256.0, 6826715.0],
                        [446687.0, 6829012.0],
                        [441174.0, 6828584.0],
                        [437568.0, 6825109.0],
                        [429868.0, 6822252.0],
                        [422197.0, 6821752.0],
                        [414934.0, 6829326.0],
                        [407934.0, 6831360.0],
                        [404267.0, 6828490.0],
                        [399495.0, 6830885.0],
                    ]
                ],
            },
            "attributes": {"CODE_DEPT": 53, "NOM_DEPT": "MAYENNE"},
        },
                1: {
            "geometry": {
                "type": "Polygon",
                "bbox": (698137.0, 6861428.0, 790134.0, 6997000.0),
                "coordinates": [
                    [
                        [776081.0, 6923412.0],
                        [775403.0, 6934852.0],
                        [777906.0, 6941851.0],
                        [774574.0, 6946610.0],
                        [779463.0, 6948255.0],
                        [781387.0, 6953785.0],
                        [790134.0, 6962730.0],
                        [787172.0, 6965431.0],
                        [789845.0, 6973793.0],
                        [788558.0, 6985051.0],
                        [781905.0, 6987282.0],
                        [778060.0, 6986162.0],
                        [770359.0, 6988977.0],
                        [766237.0, 6992385.0],
                        [753505.0, 6995276.0],
                        [751253.0, 6997000.0],
                        [744014.0, 6992056.0],
                        [739058.0, 6995179.0],
                        [735248.0, 6991264.0],
                        [725313.0, 6993104.0],
                        [720100.0, 6990781.0],
                        [716534.0, 6992565.0],
                        [712391.0, 6990404.0],
                        [713833.0, 6986563.0],
                        [708480.0, 6979518.0],
                        [705667.0, 6969289.0],
                        [708546.0, 6956332.0],
                        [707064.0, 6950845.0],
                        [709520.0, 6938240.0],
                        [706939.0, 6934901.0],
                        [711648.0, 6928031.0],
                        [706805.0, 6926038.0],
                        [706929.0, 6919738.0],
                        [698137.0, 6911415.0],
                        [701957.0, 6908433.0],
                        [704672.0, 6899225.0],
                        [710189.0, 6894765.0],
                        [705248.0, 6890863.0],
                        [712067.0, 6888882.0],
                        [712559.0, 6879371.0],
                        [722321.0, 6872132.0],
                        [724211.0, 6867685.0],
                        [729581.0, 6862815.0],
                        [735603.0, 6861428.0],
                        [738742.0, 6868146.0],
                        [744067.0, 6871735.0],
                        [747254.0, 6882494.0],
                        [743801.0, 6891376.0],
                        [745398.0, 6894771.0],
                        [751361.0, 6898188.0],
                        [747051.0, 6913033.0],
                        [761575.0, 6918670.0],
                        [767112.0, 6923360.0],
                        [775242.0, 6918312.0],
                        [776081.0, 6923412.0],
                    ]
                ],
            },
            "attributes": {"CODE_DEPT": 2, "NOM_DEPT": "AISNE"},
        },
                2: {
            "geometry": {
                "type": "Polygon",
                "bbox": (598361.0, 6867928.0, 670084.0, 6904387.0),
                "coordinates": [
                    [
                        [598361.0, 6887345.0],
                        [603102.0, 6887292.0],
                        [606678.0, 6883543.0],
                        [614076.0, 6886919.0],
                        [622312.0, 6880731.0],
                        [628641.0, 6878089.0],
                        [633062.0, 6879807.0],
                        [641836.0, 6872490.0],
                        [641404.0, 6867928.0],
                        [648071.0, 6872567.0],
                        [653619.0, 6875101.0],
                        [660416.0, 6872923.0],
                        [667303.0, 6878971.0],
                        [670084.0, 6886723.0],
                        [659205.0, 6894147.0],
                        [652314.0, 6895981.0],
                        [649761.0, 6898738.0],
                        [645465.0, 6895048.0],
                        [633020.0, 6901508.0],
                        [626847.0, 6897876.0],
                        [618689.0, 6896449.0],
                        [612180.0, 6899061.0],
                        [608283.0, 6898554.0],
                        [605624.0, 6904387.0],
                        [603501.0, 6902160.0],
                        [601892.0, 6893098.0],
                        [598361.0, 6887345.0],
                    ]
                ],
            },
            "attributes": {"CODE_DEPT": 95, "NOM_DEPT": "VAL-D'OISE"},
        },
                3: {
            "geometry": {
                "type": "MultiPolygon",
                "bbox": (202166.0, 6704696.0, 322365.0, 6807535.0),
                "coordinates": [
                    [
                        [
                            [229520.0, 6710085.0],
                            [240383.0, 6704696.0],
                            [240163.0, 6708285.0],
                            [235835.0, 6713741.0],
                            [229006.0, 6716339.0],
                            [229520.0, 6710085.0],
                        ]
                    ],
                    [
                        [
                            [212687.0, 6770001.0],
                            [211559.0, 6762660.0],
                            [216528.0, 6752538.0],
                            [224759.0, 6753321.0],
                            [234540.0, 6747533.0],
                            [234220.0, 6745025.0],
                            [240082.0, 6736634.0],
                            [251238.0, 6736509.0],
                            [260889.0, 6740570.0],
                            [266327.0, 6740184.0],
                            [271833.0, 6736526.0],
                            [269308.0, 6731426.0],
                            [263161.0, 6733044.0],
                            [258643.0, 6731063.0],
                            [263631.0, 6725691.0],
                            [274085.0, 6728424.0],
                            [283689.0, 6728526.0],
                            [290663.0, 6724762.0],
                            [288997.0, 6719519.0],
                            [300067.0, 6720583.0],
                            [315995.0, 6726944.0],
                            [317487.0, 6738014.0],
                            [315562.0, 6748257.0],
                            [318803.0, 6749864.0],
                            [322365.0, 6758359.0],
                            [317839.0, 6765781.0],
                            [320890.0, 6769878.0],
                            [317014.0, 6776765.0],
                            [309516.0, 6779524.0],
                            [306739.0, 6782705.0],
                            [310549.0, 6787938.0],
                            [306966.0, 6794650.0],
                            [300637.0, 6793781.0],
                            [298204.0, 6799128.0],
                            [291749.0, 6798375.0],
                            [285132.0, 6789099.0],
                            [280665.0, 6785525.0],
                            [277875.0, 6787107.0],
                            [279762.0, 6794931.0],
                            [270150.0, 6795768.0],
                            [252150.0, 6805897.0],
                            [246074.0, 6807146.0],
                            [242780.0, 6802066.0],
                            [233945.0, 6800703.0],
                            [229439.0, 6804532.0],
                            [212675.0, 6807535.0],
                            [202658.0, 6804638.0],
                            [202166.0, 6798131.0],
                            [205220.0, 6785800.0],
                            [211608.0, 6786141.0],
                            [216607.0, 6782805.0],
                            [223352.0, 6780867.0],
                            [221788.0, 6771592.0],
                            [212687.0, 6770001.0],
                        ]
                    ],
                ],
            },
            "attributes": {"CODE_DEPT": 56, "NOM_DEPT": "MORBIHAN"},
        },
            }
        }
    },
    11: {
        "feature_list": feature_list_data_and_geometry,
        "geolayer_name": 'data_and_geometries',
        "field_name_filter": ['NOM_DEPT', 'CODE_DEPT'],
        "force_field_conversion": True,
        "bbox_extent": True,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": 'data_and_geometries',
                "fields": {
                    "CODE_DEPT": {"type": "Integer", "index": 1},
                    "NOM_DEPT": {"type": "String", "width": 10, "index": 0}
                },
                "geometry_ref": {
                    "type": {
                        'Polygon',
                        'MultiPolygon'
                    },
                    "extent": (202166.0, 6704696.0, 790134.0, 6997000.0),
                }
            },
            "features": {
                0: {
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (382932.0, 6743442.0, 474394.0, 6833996.0),
                        "coordinates": [
                            [
                                [399495.0, 6830885.0],
                                [398130.0, 6822559.0],
                                [400321.0, 6810723.0],
                                [395852.0, 6803336.0],
                                [398626.0, 6784333.0],
                                [400465.0, 6781914.0],
                                [400197.0, 6773697.0],
                                [394099.0, 6773357.0],
                                [390140.0, 6770978.0],
                                [386941.0, 6760260.0],
                                [382932.0, 6754022.0],
                                [389872.0, 6749698.0],
                                [393110.0, 6750366.0],
                                [402067.0, 6747685.0],
                                [404251.0, 6751414.0],
                                [412442.0, 6746090.0],
                                [419671.0, 6744167.0],
                                [429458.0, 6743442.0],
                                [440863.0, 6746201.0],
                                [446732.0, 6745443.0],
                                [446459.0, 6750432.0],
                                [442128.0, 6753611.0],
                                [448124.0, 6758669.0],
                                [447308.0, 6764356.0],
                                [455060.0, 6767070.0],
                                [451057.0, 6776681.0],
                                [459373.0, 6778102.0],
                                [460615.0, 6783387.0],
                                [458409.0, 6789055.0],
                                [466280.0, 6794064.0],
                                [465298.0, 6799724.0],
                                [467628.0, 6811401.0],
                                [473893.0, 6813452.0],
                                [474394.0, 6821359.0],
                                [467262.0, 6822174.0],
                                [466087.0, 6830999.0],
                                [463434.0, 6833996.0],
                                [457920.0, 6827997.0],
                                [451256.0, 6826715.0],
                                [446687.0, 6829012.0],
                                [441174.0, 6828584.0],
                                [437568.0, 6825109.0],
                                [429868.0, 6822252.0],
                                [422197.0, 6821752.0],
                                [414934.0, 6829326.0],
                                [407934.0, 6831360.0],
                                [404267.0, 6828490.0],
                                [399495.0, 6830885.0],
                            ]
                        ],
                    },
                    "attributes": {"CODE_DEPT": 53, "NOM_DEPT": "MAYENNE"},
                },
                1: {
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (698137.0, 6861428.0, 790134.0, 6997000.0),
                        "coordinates": [
                            [
                                [776081.0, 6923412.0],
                                [775403.0, 6934852.0],
                                [777906.0, 6941851.0],
                                [774574.0, 6946610.0],
                                [779463.0, 6948255.0],
                                [781387.0, 6953785.0],
                                [790134.0, 6962730.0],
                                [787172.0, 6965431.0],
                                [789845.0, 6973793.0],
                                [788558.0, 6985051.0],
                                [781905.0, 6987282.0],
                                [778060.0, 6986162.0],
                                [770359.0, 6988977.0],
                                [766237.0, 6992385.0],
                                [753505.0, 6995276.0],
                                [751253.0, 6997000.0],
                                [744014.0, 6992056.0],
                                [739058.0, 6995179.0],
                                [735248.0, 6991264.0],
                                [725313.0, 6993104.0],
                                [720100.0, 6990781.0],
                                [716534.0, 6992565.0],
                                [712391.0, 6990404.0],
                                [713833.0, 6986563.0],
                                [708480.0, 6979518.0],
                                [705667.0, 6969289.0],
                                [708546.0, 6956332.0],
                                [707064.0, 6950845.0],
                                [709520.0, 6938240.0],
                                [706939.0, 6934901.0],
                                [711648.0, 6928031.0],
                                [706805.0, 6926038.0],
                                [706929.0, 6919738.0],
                                [698137.0, 6911415.0],
                                [701957.0, 6908433.0],
                                [704672.0, 6899225.0],
                                [710189.0, 6894765.0],
                                [705248.0, 6890863.0],
                                [712067.0, 6888882.0],
                                [712559.0, 6879371.0],
                                [722321.0, 6872132.0],
                                [724211.0, 6867685.0],
                                [729581.0, 6862815.0],
                                [735603.0, 6861428.0],
                                [738742.0, 6868146.0],
                                [744067.0, 6871735.0],
                                [747254.0, 6882494.0],
                                [743801.0, 6891376.0],
                                [745398.0, 6894771.0],
                                [751361.0, 6898188.0],
                                [747051.0, 6913033.0],
                                [761575.0, 6918670.0],
                                [767112.0, 6923360.0],
                                [775242.0, 6918312.0],
                                [776081.0, 6923412.0],
                            ]
                        ],
                    },
                    "attributes": {"CODE_DEPT": 2, "NOM_DEPT": "AISNE"},
                },
                2: {
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (598361.0, 6867928.0, 670084.0, 6904387.0),
                        "coordinates": [
                            [
                                [598361.0, 6887345.0],
                                [603102.0, 6887292.0],
                                [606678.0, 6883543.0],
                                [614076.0, 6886919.0],
                                [622312.0, 6880731.0],
                                [628641.0, 6878089.0],
                                [633062.0, 6879807.0],
                                [641836.0, 6872490.0],
                                [641404.0, 6867928.0],
                                [648071.0, 6872567.0],
                                [653619.0, 6875101.0],
                                [660416.0, 6872923.0],
                                [667303.0, 6878971.0],
                                [670084.0, 6886723.0],
                                [659205.0, 6894147.0],
                                [652314.0, 6895981.0],
                                [649761.0, 6898738.0],
                                [645465.0, 6895048.0],
                                [633020.0, 6901508.0],
                                [626847.0, 6897876.0],
                                [618689.0, 6896449.0],
                                [612180.0, 6899061.0],
                                [608283.0, 6898554.0],
                                [605624.0, 6904387.0],
                                [603501.0, 6902160.0],
                                [601892.0, 6893098.0],
                                [598361.0, 6887345.0],
                            ]
                        ],
                    },
                    "attributes": {"CODE_DEPT": 95, "NOM_DEPT": "VAL-D'OISE"},
                },
                3: {
                    "geometry": {
                        "type": "MultiPolygon",
                        "bbox": (202166.0, 6704696.0, 322365.0, 6807535.0),
                        "coordinates": [
                            [
                                [
                                    [229520.0, 6710085.0],
                                    [240383.0, 6704696.0],
                                    [240163.0, 6708285.0],
                                    [235835.0, 6713741.0],
                                    [229006.0, 6716339.0],
                                    [229520.0, 6710085.0],
                                ]
                            ],
                            [
                                [
                                    [212687.0, 6770001.0],
                                    [211559.0, 6762660.0],
                                    [216528.0, 6752538.0],
                                    [224759.0, 6753321.0],
                                    [234540.0, 6747533.0],
                                    [234220.0, 6745025.0],
                                    [240082.0, 6736634.0],
                                    [251238.0, 6736509.0],
                                    [260889.0, 6740570.0],
                                    [266327.0, 6740184.0],
                                    [271833.0, 6736526.0],
                                    [269308.0, 6731426.0],
                                    [263161.0, 6733044.0],
                                    [258643.0, 6731063.0],
                                    [263631.0, 6725691.0],
                                    [274085.0, 6728424.0],
                                    [283689.0, 6728526.0],
                                    [290663.0, 6724762.0],
                                    [288997.0, 6719519.0],
                                    [300067.0, 6720583.0],
                                    [315995.0, 6726944.0],
                                    [317487.0, 6738014.0],
                                    [315562.0, 6748257.0],
                                    [318803.0, 6749864.0],
                                    [322365.0, 6758359.0],
                                    [317839.0, 6765781.0],
                                    [320890.0, 6769878.0],
                                    [317014.0, 6776765.0],
                                    [309516.0, 6779524.0],
                                    [306739.0, 6782705.0],
                                    [310549.0, 6787938.0],
                                    [306966.0, 6794650.0],
                                    [300637.0, 6793781.0],
                                    [298204.0, 6799128.0],
                                    [291749.0, 6798375.0],
                                    [285132.0, 6789099.0],
                                    [280665.0, 6785525.0],
                                    [277875.0, 6787107.0],
                                    [279762.0, 6794931.0],
                                    [270150.0, 6795768.0],
                                    [252150.0, 6805897.0],
                                    [246074.0, 6807146.0],
                                    [242780.0, 6802066.0],
                                    [233945.0, 6800703.0],
                                    [229439.0, 6804532.0],
                                    [212675.0, 6807535.0],
                                    [202658.0, 6804638.0],
                                    [202166.0, 6798131.0],
                                    [205220.0, 6785800.0],
                                    [211608.0, 6786141.0],
                                    [216607.0, 6782805.0],
                                    [223352.0, 6780867.0],
                                    [221788.0, 6771592.0],
                                    [212687.0, 6770001.0],
                                ]
                            ],
                        ],
                    },
                    "attributes": {"CODE_DEPT": 56, "NOM_DEPT": "MORBIHAN"},
                },
            }
        }
    },
    12: {
        "feature_list": feature_list_data_and_geometry,
        "geolayer_name": 'data_and_geometries',
        "field_name_filter": ['NOM_DEPT'],
        "force_field_conversion": True,
        "bbox_extent": True,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": 'data_and_geometries',
                "fields": {
                    "NOM_DEPT": {"type": "String", "width": 10, "index": 0}
                },
                "geometry_ref": {
                    "type": {
                        'Polygon',
                        'MultiPolygon'
                    },
                    "extent": (202166.0, 6704696.0, 790134.0, 6997000.0),
                }
            },
            "features": {
                0: {
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (382932.0, 6743442.0, 474394.0, 6833996.0),
                        "coordinates": [
                            [
                                [399495.0, 6830885.0],
                                [398130.0, 6822559.0],
                                [400321.0, 6810723.0],
                                [395852.0, 6803336.0],
                                [398626.0, 6784333.0],
                                [400465.0, 6781914.0],
                                [400197.0, 6773697.0],
                                [394099.0, 6773357.0],
                                [390140.0, 6770978.0],
                                [386941.0, 6760260.0],
                                [382932.0, 6754022.0],
                                [389872.0, 6749698.0],
                                [393110.0, 6750366.0],
                                [402067.0, 6747685.0],
                                [404251.0, 6751414.0],
                                [412442.0, 6746090.0],
                                [419671.0, 6744167.0],
                                [429458.0, 6743442.0],
                                [440863.0, 6746201.0],
                                [446732.0, 6745443.0],
                                [446459.0, 6750432.0],
                                [442128.0, 6753611.0],
                                [448124.0, 6758669.0],
                                [447308.0, 6764356.0],
                                [455060.0, 6767070.0],
                                [451057.0, 6776681.0],
                                [459373.0, 6778102.0],
                                [460615.0, 6783387.0],
                                [458409.0, 6789055.0],
                                [466280.0, 6794064.0],
                                [465298.0, 6799724.0],
                                [467628.0, 6811401.0],
                                [473893.0, 6813452.0],
                                [474394.0, 6821359.0],
                                [467262.0, 6822174.0],
                                [466087.0, 6830999.0],
                                [463434.0, 6833996.0],
                                [457920.0, 6827997.0],
                                [451256.0, 6826715.0],
                                [446687.0, 6829012.0],
                                [441174.0, 6828584.0],
                                [437568.0, 6825109.0],
                                [429868.0, 6822252.0],
                                [422197.0, 6821752.0],
                                [414934.0, 6829326.0],
                                [407934.0, 6831360.0],
                                [404267.0, 6828490.0],
                                [399495.0, 6830885.0],
                            ]
                        ],
                    },
                    "attributes": {"NOM_DEPT": "MAYENNE"},
                },
                1: {
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (698137.0, 6861428.0, 790134.0, 6997000.0),
                        "coordinates": [
                            [
                                [776081.0, 6923412.0],
                                [775403.0, 6934852.0],
                                [777906.0, 6941851.0],
                                [774574.0, 6946610.0],
                                [779463.0, 6948255.0],
                                [781387.0, 6953785.0],
                                [790134.0, 6962730.0],
                                [787172.0, 6965431.0],
                                [789845.0, 6973793.0],
                                [788558.0, 6985051.0],
                                [781905.0, 6987282.0],
                                [778060.0, 6986162.0],
                                [770359.0, 6988977.0],
                                [766237.0, 6992385.0],
                                [753505.0, 6995276.0],
                                [751253.0, 6997000.0],
                                [744014.0, 6992056.0],
                                [739058.0, 6995179.0],
                                [735248.0, 6991264.0],
                                [725313.0, 6993104.0],
                                [720100.0, 6990781.0],
                                [716534.0, 6992565.0],
                                [712391.0, 6990404.0],
                                [713833.0, 6986563.0],
                                [708480.0, 6979518.0],
                                [705667.0, 6969289.0],
                                [708546.0, 6956332.0],
                                [707064.0, 6950845.0],
                                [709520.0, 6938240.0],
                                [706939.0, 6934901.0],
                                [711648.0, 6928031.0],
                                [706805.0, 6926038.0],
                                [706929.0, 6919738.0],
                                [698137.0, 6911415.0],
                                [701957.0, 6908433.0],
                                [704672.0, 6899225.0],
                                [710189.0, 6894765.0],
                                [705248.0, 6890863.0],
                                [712067.0, 6888882.0],
                                [712559.0, 6879371.0],
                                [722321.0, 6872132.0],
                                [724211.0, 6867685.0],
                                [729581.0, 6862815.0],
                                [735603.0, 6861428.0],
                                [738742.0, 6868146.0],
                                [744067.0, 6871735.0],
                                [747254.0, 6882494.0],
                                [743801.0, 6891376.0],
                                [745398.0, 6894771.0],
                                [751361.0, 6898188.0],
                                [747051.0, 6913033.0],
                                [761575.0, 6918670.0],
                                [767112.0, 6923360.0],
                                [775242.0, 6918312.0],
                                [776081.0, 6923412.0],
                            ]
                        ],
                    },
                    "attributes": {"NOM_DEPT": "AISNE"},
                },
                2: {
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (598361.0, 6867928.0, 670084.0, 6904387.0),
                        "coordinates": [
                            [
                                [598361.0, 6887345.0],
                                [603102.0, 6887292.0],
                                [606678.0, 6883543.0],
                                [614076.0, 6886919.0],
                                [622312.0, 6880731.0],
                                [628641.0, 6878089.0],
                                [633062.0, 6879807.0],
                                [641836.0, 6872490.0],
                                [641404.0, 6867928.0],
                                [648071.0, 6872567.0],
                                [653619.0, 6875101.0],
                                [660416.0, 6872923.0],
                                [667303.0, 6878971.0],
                                [670084.0, 6886723.0],
                                [659205.0, 6894147.0],
                                [652314.0, 6895981.0],
                                [649761.0, 6898738.0],
                                [645465.0, 6895048.0],
                                [633020.0, 6901508.0],
                                [626847.0, 6897876.0],
                                [618689.0, 6896449.0],
                                [612180.0, 6899061.0],
                                [608283.0, 6898554.0],
                                [605624.0, 6904387.0],
                                [603501.0, 6902160.0],
                                [601892.0, 6893098.0],
                                [598361.0, 6887345.0],
                            ]
                        ],
                    },
                    "attributes": {"NOM_DEPT": "VAL-D'OISE"},
                },
                3: {
                    "geometry": {
                        "type": "MultiPolygon",
                        "bbox": (202166.0, 6704696.0, 322365.0, 6807535.0),
                        "coordinates": [
                            [
                                [
                                    [229520.0, 6710085.0],
                                    [240383.0, 6704696.0],
                                    [240163.0, 6708285.0],
                                    [235835.0, 6713741.0],
                                    [229006.0, 6716339.0],
                                    [229520.0, 6710085.0],
                                ]
                            ],
                            [
                                [
                                    [212687.0, 6770001.0],
                                    [211559.0, 6762660.0],
                                    [216528.0, 6752538.0],
                                    [224759.0, 6753321.0],
                                    [234540.0, 6747533.0],
                                    [234220.0, 6745025.0],
                                    [240082.0, 6736634.0],
                                    [251238.0, 6736509.0],
                                    [260889.0, 6740570.0],
                                    [266327.0, 6740184.0],
                                    [271833.0, 6736526.0],
                                    [269308.0, 6731426.0],
                                    [263161.0, 6733044.0],
                                    [258643.0, 6731063.0],
                                    [263631.0, 6725691.0],
                                    [274085.0, 6728424.0],
                                    [283689.0, 6728526.0],
                                    [290663.0, 6724762.0],
                                    [288997.0, 6719519.0],
                                    [300067.0, 6720583.0],
                                    [315995.0, 6726944.0],
                                    [317487.0, 6738014.0],
                                    [315562.0, 6748257.0],
                                    [318803.0, 6749864.0],
                                    [322365.0, 6758359.0],
                                    [317839.0, 6765781.0],
                                    [320890.0, 6769878.0],
                                    [317014.0, 6776765.0],
                                    [309516.0, 6779524.0],
                                    [306739.0, 6782705.0],
                                    [310549.0, 6787938.0],
                                    [306966.0, 6794650.0],
                                    [300637.0, 6793781.0],
                                    [298204.0, 6799128.0],
                                    [291749.0, 6798375.0],
                                    [285132.0, 6789099.0],
                                    [280665.0, 6785525.0],
                                    [277875.0, 6787107.0],
                                    [279762.0, 6794931.0],
                                    [270150.0, 6795768.0],
                                    [252150.0, 6805897.0],
                                    [246074.0, 6807146.0],
                                    [242780.0, 6802066.0],
                                    [233945.0, 6800703.0],
                                    [229439.0, 6804532.0],
                                    [212675.0, 6807535.0],
                                    [202658.0, 6804638.0],
                                    [202166.0, 6798131.0],
                                    [205220.0, 6785800.0],
                                    [211608.0, 6786141.0],
                                    [216607.0, 6782805.0],
                                    [223352.0, 6780867.0],
                                    [221788.0, 6771592.0],
                                    [212687.0, 6770001.0],
                                ]
                            ],
                        ],
                    },
                    "attributes": {"NOM_DEPT": "MORBIHAN"},
                },
            }
        }
    },
    13: {
        "feature_list": feature_list_data_and_geometry,
        "geolayer_name": 'data_and_geometries',
        "field_name_filter": 'NOM_DEPT',
        "force_field_conversion": True,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "bbox_extent": True,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": 'data_and_geometries',
                "fields": {
                    "NOM_DEPT": {"type": "String", "width": 10, "index": 0}
                },
                "geometry_ref": {
                    "type": {
                        'Polygon',
                        'MultiPolygon'
                    },
                    "extent": (202166.0, 6704696.0, 790134.0, 6997000.0),
                }
            },
            "features": {
                0: {
                    "attributes": {"NOM_DEPT": "MAYENNE"},
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (382932.0, 6743442.0, 474394.0, 6833996.0),
                        "coordinates": [
                            [
                                [399495.0, 6830885.0],
                                [398130.0, 6822559.0],
                                [400321.0, 6810723.0],
                                [395852.0, 6803336.0],
                                [398626.0, 6784333.0],
                                [400465.0, 6781914.0],
                                [400197.0, 6773697.0],
                                [394099.0, 6773357.0],
                                [390140.0, 6770978.0],
                                [386941.0, 6760260.0],
                                [382932.0, 6754022.0],
                                [389872.0, 6749698.0],
                                [393110.0, 6750366.0],
                                [402067.0, 6747685.0],
                                [404251.0, 6751414.0],
                                [412442.0, 6746090.0],
                                [419671.0, 6744167.0],
                                [429458.0, 6743442.0],
                                [440863.0, 6746201.0],
                                [446732.0, 6745443.0],
                                [446459.0, 6750432.0],
                                [442128.0, 6753611.0],
                                [448124.0, 6758669.0],
                                [447308.0, 6764356.0],
                                [455060.0, 6767070.0],
                                [451057.0, 6776681.0],
                                [459373.0, 6778102.0],
                                [460615.0, 6783387.0],
                                [458409.0, 6789055.0],
                                [466280.0, 6794064.0],
                                [465298.0, 6799724.0],
                                [467628.0, 6811401.0],
                                [473893.0, 6813452.0],
                                [474394.0, 6821359.0],
                                [467262.0, 6822174.0],
                                [466087.0, 6830999.0],
                                [463434.0, 6833996.0],
                                [457920.0, 6827997.0],
                                [451256.0, 6826715.0],
                                [446687.0, 6829012.0],
                                [441174.0, 6828584.0],
                                [437568.0, 6825109.0],
                                [429868.0, 6822252.0],
                                [422197.0, 6821752.0],
                                [414934.0, 6829326.0],
                                [407934.0, 6831360.0],
                                [404267.0, 6828490.0],
                                [399495.0, 6830885.0],
                            ]
                        ],
                    },
                },
                1: {
                    "attributes": {"NOM_DEPT": "AISNE"},
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (698137.0, 6861428.0, 790134.0, 6997000.0),
                        "coordinates": [
                            [
                                [776081.0, 6923412.0],
                                [775403.0, 6934852.0],
                                [777906.0, 6941851.0],
                                [774574.0, 6946610.0],
                                [779463.0, 6948255.0],
                                [781387.0, 6953785.0],
                                [790134.0, 6962730.0],
                                [787172.0, 6965431.0],
                                [789845.0, 6973793.0],
                                [788558.0, 6985051.0],
                                [781905.0, 6987282.0],
                                [778060.0, 6986162.0],
                                [770359.0, 6988977.0],
                                [766237.0, 6992385.0],
                                [753505.0, 6995276.0],
                                [751253.0, 6997000.0],
                                [744014.0, 6992056.0],
                                [739058.0, 6995179.0],
                                [735248.0, 6991264.0],
                                [725313.0, 6993104.0],
                                [720100.0, 6990781.0],
                                [716534.0, 6992565.0],
                                [712391.0, 6990404.0],
                                [713833.0, 6986563.0],
                                [708480.0, 6979518.0],
                                [705667.0, 6969289.0],
                                [708546.0, 6956332.0],
                                [707064.0, 6950845.0],
                                [709520.0, 6938240.0],
                                [706939.0, 6934901.0],
                                [711648.0, 6928031.0],
                                [706805.0, 6926038.0],
                                [706929.0, 6919738.0],
                                [698137.0, 6911415.0],
                                [701957.0, 6908433.0],
                                [704672.0, 6899225.0],
                                [710189.0, 6894765.0],
                                [705248.0, 6890863.0],
                                [712067.0, 6888882.0],
                                [712559.0, 6879371.0],
                                [722321.0, 6872132.0],
                                [724211.0, 6867685.0],
                                [729581.0, 6862815.0],
                                [735603.0, 6861428.0],
                                [738742.0, 6868146.0],
                                [744067.0, 6871735.0],
                                [747254.0, 6882494.0],
                                [743801.0, 6891376.0],
                                [745398.0, 6894771.0],
                                [751361.0, 6898188.0],
                                [747051.0, 6913033.0],
                                [761575.0, 6918670.0],
                                [767112.0, 6923360.0],
                                [775242.0, 6918312.0],
                                [776081.0, 6923412.0],
                            ]
                        ],
                    },
                },
                2: {
                    "attributes": {"NOM_DEPT": "VAL-D'OISE"},
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (598361.0, 6867928.0, 670084.0, 6904387.0),
                        "coordinates": [
                            [
                                [598361.0, 6887345.0],
                                [603102.0, 6887292.0],
                                [606678.0, 6883543.0],
                                [614076.0, 6886919.0],
                                [622312.0, 6880731.0],
                                [628641.0, 6878089.0],
                                [633062.0, 6879807.0],
                                [641836.0, 6872490.0],
                                [641404.0, 6867928.0],
                                [648071.0, 6872567.0],
                                [653619.0, 6875101.0],
                                [660416.0, 6872923.0],
                                [667303.0, 6878971.0],
                                [670084.0, 6886723.0],
                                [659205.0, 6894147.0],
                                [652314.0, 6895981.0],
                                [649761.0, 6898738.0],
                                [645465.0, 6895048.0],
                                [633020.0, 6901508.0],
                                [626847.0, 6897876.0],
                                [618689.0, 6896449.0],
                                [612180.0, 6899061.0],
                                [608283.0, 6898554.0],
                                [605624.0, 6904387.0],
                                [603501.0, 6902160.0],
                                [601892.0, 6893098.0],
                                [598361.0, 6887345.0],
                            ]
                        ],
                    },
                },
                3: {
                    "attributes": {"NOM_DEPT": "MORBIHAN"},
                    "geometry": {
                        "type": "MultiPolygon",
                        "bbox": (202166.0, 6704696.0, 322365.0, 6807535.0),
                        "coordinates": [
                            [
                                [
                                    [229520.0, 6710085.0],
                                    [240383.0, 6704696.0],
                                    [240163.0, 6708285.0],
                                    [235835.0, 6713741.0],
                                    [229006.0, 6716339.0],
                                    [229520.0, 6710085.0],
                                ]
                            ],
                            [
                                [
                                    [212687.0, 6770001.0],
                                    [211559.0, 6762660.0],
                                    [216528.0, 6752538.0],
                                    [224759.0, 6753321.0],
                                    [234540.0, 6747533.0],
                                    [234220.0, 6745025.0],
                                    [240082.0, 6736634.0],
                                    [251238.0, 6736509.0],
                                    [260889.0, 6740570.0],
                                    [266327.0, 6740184.0],
                                    [271833.0, 6736526.0],
                                    [269308.0, 6731426.0],
                                    [263161.0, 6733044.0],
                                    [258643.0, 6731063.0],
                                    [263631.0, 6725691.0],
                                    [274085.0, 6728424.0],
                                    [283689.0, 6728526.0],
                                    [290663.0, 6724762.0],
                                    [288997.0, 6719519.0],
                                    [300067.0, 6720583.0],
                                    [315995.0, 6726944.0],
                                    [317487.0, 6738014.0],
                                    [315562.0, 6748257.0],
                                    [318803.0, 6749864.0],
                                    [322365.0, 6758359.0],
                                    [317839.0, 6765781.0],
                                    [320890.0, 6769878.0],
                                    [317014.0, 6776765.0],
                                    [309516.0, 6779524.0],
                                    [306739.0, 6782705.0],
                                    [310549.0, 6787938.0],
                                    [306966.0, 6794650.0],
                                    [300637.0, 6793781.0],
                                    [298204.0, 6799128.0],
                                    [291749.0, 6798375.0],
                                    [285132.0, 6789099.0],
                                    [280665.0, 6785525.0],
                                    [277875.0, 6787107.0],
                                    [279762.0, 6794931.0],
                                    [270150.0, 6795768.0],
                                    [252150.0, 6805897.0],
                                    [246074.0, 6807146.0],
                                    [242780.0, 6802066.0],
                                    [233945.0, 6800703.0],
                                    [229439.0, 6804532.0],
                                    [212675.0, 6807535.0],
                                    [202658.0, 6804638.0],
                                    [202166.0, 6798131.0],
                                    [205220.0, 6785800.0],
                                    [211608.0, 6786141.0],
                                    [216607.0, 6782805.0],
                                    [223352.0, 6780867.0],
                                    [221788.0, 6771592.0],
                                    [212687.0, 6770001.0],
                                ]
                            ],
                        ],
                    },
                },
            }
        }
    },
    14: {
        "feature_list": feature_list_data_and_geometry,
        "geolayer_name": 'data_and_geometries',
        "field_name_filter": 'NOM_DEPT',
        "force_field_conversion": True,
        "geometry_type_filter": "MultiPolygon",
        "bbox_filter": None,
        "bbox_extent": True,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": 'data_and_geometries',
                "fields": {
                    "NOM_DEPT": {"type": "String", "width": 10, "index": 0}
                },
                "geometry_ref": {
                    "type": {
                        'MultiPolygon'
                    },
                    "extent": (202166.0, 6704696.0, 322365.0, 6807535.0),
                }
            },
            "features": {
                0: {
                    "attributes": {"NOM_DEPT": "MORBIHAN"},
                    "geometry": {
                        "type": "MultiPolygon",
                        "bbox": (202166.0, 6704696.0, 322365.0, 6807535.0),
                        "coordinates": [
                            [
                                [
                                    [229520.0, 6710085.0],
                                    [240383.0, 6704696.0],
                                    [240163.0, 6708285.0],
                                    [235835.0, 6713741.0],
                                    [229006.0, 6716339.0],
                                    [229520.0, 6710085.0],
                                ]
                            ],
                            [
                                [
                                    [212687.0, 6770001.0],
                                    [211559.0, 6762660.0],
                                    [216528.0, 6752538.0],
                                    [224759.0, 6753321.0],
                                    [234540.0, 6747533.0],
                                    [234220.0, 6745025.0],
                                    [240082.0, 6736634.0],
                                    [251238.0, 6736509.0],
                                    [260889.0, 6740570.0],
                                    [266327.0, 6740184.0],
                                    [271833.0, 6736526.0],
                                    [269308.0, 6731426.0],
                                    [263161.0, 6733044.0],
                                    [258643.0, 6731063.0],
                                    [263631.0, 6725691.0],
                                    [274085.0, 6728424.0],
                                    [283689.0, 6728526.0],
                                    [290663.0, 6724762.0],
                                    [288997.0, 6719519.0],
                                    [300067.0, 6720583.0],
                                    [315995.0, 6726944.0],
                                    [317487.0, 6738014.0],
                                    [315562.0, 6748257.0],
                                    [318803.0, 6749864.0],
                                    [322365.0, 6758359.0],
                                    [317839.0, 6765781.0],
                                    [320890.0, 6769878.0],
                                    [317014.0, 6776765.0],
                                    [309516.0, 6779524.0],
                                    [306739.0, 6782705.0],
                                    [310549.0, 6787938.0],
                                    [306966.0, 6794650.0],
                                    [300637.0, 6793781.0],
                                    [298204.0, 6799128.0],
                                    [291749.0, 6798375.0],
                                    [285132.0, 6789099.0],
                                    [280665.0, 6785525.0],
                                    [277875.0, 6787107.0],
                                    [279762.0, 6794931.0],
                                    [270150.0, 6795768.0],
                                    [252150.0, 6805897.0],
                                    [246074.0, 6807146.0],
                                    [242780.0, 6802066.0],
                                    [233945.0, 6800703.0],
                                    [229439.0, 6804532.0],
                                    [212675.0, 6807535.0],
                                    [202658.0, 6804638.0],
                                    [202166.0, 6798131.0],
                                    [205220.0, 6785800.0],
                                    [211608.0, 6786141.0],
                                    [216607.0, 6782805.0],
                                    [223352.0, 6780867.0],
                                    [221788.0, 6771592.0],
                                    [212687.0, 6770001.0],
                                ]
                            ],
                        ],
                    },
                },
            }
        }
    },
    15: {
        "feature_list": feature_list_data_and_geometry,
        "geolayer_name": 'data_and_geometries',
        "field_name_filter": 'NOM_DEPT',
        "force_field_conversion": True,
        "geometry_type_filter": "Polygon",
        "bbox_filter": (599361, 6868928, 669084, 6903387),
        "bbox_extent": True,
        "crs": None,
        "return_value": {
            "metadata": {
                "name": 'data_and_geometries',
                "fields": {
                    "NOM_DEPT": {"type": "String", "width": 10, "index": 0}
                },
                "geometry_ref": {
                    "type": {
                        'Polygon'
                    },
                    "extent": (598361.0, 6867928.0, 670084.0, 6904387.0),
                }
            },
            "features": {
                0: {
                    "attributes": {"NOM_DEPT": "VAL-D'OISE"},
                    "geometry": {
                        "type": "Polygon",
                        "bbox": (598361.0, 6867928.0, 670084.0, 6904387.0),
                        "coordinates": [
                            [
                                [598361.0, 6887345.0],
                                [603102.0, 6887292.0],
                                [606678.0, 6883543.0],
                                [614076.0, 6886919.0],
                                [622312.0, 6880731.0],
                                [628641.0, 6878089.0],
                                [633062.0, 6879807.0],
                                [641836.0, 6872490.0],
                                [641404.0, 6867928.0],
                                [648071.0, 6872567.0],
                                [653619.0, 6875101.0],
                                [660416.0, 6872923.0],
                                [667303.0, 6878971.0],
                                [670084.0, 6886723.0],
                                [659205.0, 6894147.0],
                                [652314.0, 6895981.0],
                                [649761.0, 6898738.0],
                                [645465.0, 6895048.0],
                                [633020.0, 6901508.0],
                                [626847.0, 6897876.0],
                                [618689.0, 6896449.0],
                                [612180.0, 6899061.0],
                                [608283.0, 6898554.0],
                                [605624.0, 6904387.0],
                                [603501.0, 6902160.0],
                                [601892.0, 6893098.0],
                                [598361.0, 6887345.0],
                            ]
                        ],
                    },
                },
            }
        }
    },
    16: {
        "feature_list": feature_list_data_and_geometry,
        "geolayer_name": 'data_and_geometries',
        "field_name_filter": None,
        "force_field_conversion": False,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "bbox_extent": False,
        "crs": 2154,
        "serialize": True,
        "return_value": feature_list_data_and_geometry_serialized_geolayer

    },
    17: {
        "feature_list": feature_list_bytes_attributes,
        "geolayer_name": 'bytes_values',
        "field_name_filter": None,
        "force_field_conversion": False,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "bbox_extent": False,
        "crs": None,
        "serialize": False,
        "return_value": geolayer_fields_with_bytes_values
    },
    18: {
        "feature_list": feature_list_bytes_attributes,
        "geolayer_name": 'bytes_values',
        "field_name_filter": None,
        "force_field_conversion": True,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "bbox_extent": False,
        "crs": None,
        "serialize": False,
        "return_value": geolayer_fields_with_bytes_values_forced
    }
}

drop_field_parameters = {
    0: {
        "geolayer": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 0},
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 1},
                    'field_real': {'type': 'String', 'width': 7, 'index': 2},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 3},
                    'field_string': {'type': 'String', 'width': 26, 'index': 4},
                    'field_date': {'type': 'Date', 'index': 5},
                    'field_time': {'type': 'String', 'width': 15, 'index': 6},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 7},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 8},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 9},
                    'field_datetime': {'type': 'DateTime', 'index': 10}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer": 586.,
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_string": None,
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                    },
                },
                1: {
                    "attributes": {
                        "field_integer": 1466.,
                        "field_integer_list": "[987, 2345.0]", #  good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "salut",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999),
                        "field_binary": str(b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'),
                        "field_boolean": "False",
                    }
                },
                2: {
                    "attributes": {
                        "field_integer": 149.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "2020-03-31 11:22:10.000999",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999),
                        "field_binary": None,
                        "field_boolean": "1",
                    }
                }
            }
        },
        "field_name_to_drop": 'field_integer',
        "return_value": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 0},
                    'field_real': {'type': 'String', 'width': 7, 'index': 1},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 2},
                    'field_string': {'type': 'String', 'width': 26, 'index': 3},
                    'field_date': {'type': 'Date', 'index': 4},
                    'field_time': {'type': 'String', 'width': 15, 'index': 5},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 6},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 7},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 8},
                    'field_datetime': {'type': 'DateTime', 'index': 9}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_string": None,
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                    },
                },
                1: {
                    "attributes": {
                        "field_integer_list": "[987, 2345.0]", #  good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "salut",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999),
                        "field_binary": str(b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'),
                        "field_boolean": "False",
                    }
                },
                2: {
                    "attributes": {
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "2020-03-31 11:22:10.000999",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999),
                        "field_binary": None,
                        "field_boolean": "1",
                    }
                }
            }
        }
    },
    1: {
        "geolayer": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 0},
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 1},
                    'field_real': {'type': 'String', 'width': 7, 'index': 2},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 3},
                    'field_string': {'type': 'String', 'width': 26, 'index': 4},
                    'field_date': {'type': 'Date', 'index': 5},
                    'field_time': {'type': 'String', 'width': 15, 'index': 6},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 7},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 8},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 9},
                    'field_datetime': {'type': 'DateTime', 'index': 10}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer": 586.,
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_string": None,
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                        microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                    },
                },
                1: {
                    "attributes": {
                        "field_integer": 1466.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "salut",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                            microsecond=999),
                        "field_binary": str(b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'),
                        "field_boolean": "False",
                    }
                },
                2: {
                    "attributes": {
                        "field_integer": 149.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "2020-03-31 11:22:10.000999",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                            microsecond=999),
                        "field_binary": None,
                        "field_boolean": "1",
                    }
                }
            }
        },
        "field_name_to_drop": 'field_datetime',
        "return_value": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 0},
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 1},
                    'field_real': {'type': 'String', 'width': 7, 'index': 2},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 3},
                    'field_string': {'type': 'String', 'width': 26, 'index': 4},
                    'field_date': {'type': 'Date', 'index': 5},
                    'field_time': {'type': 'String', 'width': 15, 'index': 6},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 7},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 8},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 9},
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer": 586.,
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_string": None,
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                    },
                },
                1: {
                    "attributes": {
                        "field_integer": 1466.,
                        "field_integer_list": "[987, 2345.0]", #  good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "salut",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_binary": str(b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'),
                        "field_boolean": "False",
                    }
                },
                2: {
                    "attributes": {
                        "field_integer": 149.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "2020-03-31 11:22:10.000999",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_binary": None,
                        "field_boolean": "1",
                    }
                }
            }
        }
    },
    2: {
        "geolayer": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 0},
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 1},
                    'field_real': {'type': 'String', 'width': 7, 'index': 2},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 3},
                    'field_string': {'type': 'String', 'width': 26, 'index': 4},
                    'field_date': {'type': 'Date', 'index': 5},
                    'field_time': {'type': 'String', 'width': 15, 'index': 6},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 7},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 8},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 9},
                    'field_datetime': {'type': 'DateTime', 'index': 10}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer": 586.,
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_string": None,
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                        microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                    },
                },
                1: {
                    "attributes": {
                        "field_integer": 1466.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "salut",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                            microsecond=999),
                        "field_binary": str(b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'),
                        "field_boolean": "False",
                    }
                },
                2: {
                    "attributes": {
                        "field_integer": 149.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "2020-03-31 11:22:10.000999",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                            microsecond=999),
                        "field_binary": None,
                        "field_boolean": "1",
                    }
                }
            }
        },
        "field_name_to_drop": 'field_string',
        "return_value": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 0},
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 1},
                    'field_real': {'type': 'String', 'width': 7, 'index': 2},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 3},
                    'field_date': {'type': 'Date', 'index': 4},
                    'field_time': {'type': 'String', 'width': 15, 'index': 5},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 6},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 7},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 8},
                    'field_datetime': {'type': 'DateTime', 'index': 9}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer": 586.,
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                        microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                    },
                },
                1: {
                    "attributes": {
                        "field_integer": 1466.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                            microsecond=999),
                        "field_binary": str(b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'),
                        "field_boolean": "False",
                    }
                },
                2: {
                    "attributes": {
                        "field_integer": 149.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                            microsecond=999),
                        "field_binary": None,
                        "field_boolean": "1",
                    }
                }
            }
        },
    },
    3: {
        "geolayer": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 0},
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 1},
                    'field_real': {'type': 'String', 'width': 7, 'index': 2},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 3},
                    'field_string': {'type': 'String', 'width': 26, 'index': 4},
                    'field_date': {'type': 'Date', 'index': 5},
                    'field_time': {'type': 'String', 'width': 15, 'index': 6},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 7},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 8},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 9},
                    'field_datetime': {'type': 'DateTime', 'index': 10}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer": 586.,
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_string": None,
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                        microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                    },
                },
                1: {
                    "attributes": {
                        "field_integer": 1466.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "salut",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                            microsecond=999),
                        "field_binary": str(b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'),
                        "field_boolean": "False",
                    }
                },
                2: {
                    "attributes": {
                        "field_integer": 149.,
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string": "2020-03-31 11:22:10.000999",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_datetime": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                            microsecond=999),
                        "field_binary": None,
                        "field_boolean": "1",
                    }
                }
            }
        },
        "field_name_to_drop": ['field_string', 'field_integer', 'field_datetime'],
        "return_value": {
            "metadata": {
                "name": "new_geolayer",
                "fields": {
                    'field_integer_list': {'type': 'String', 'width': 13, 'index': 0},
                    'field_real': {'type': 'String', 'width': 7, 'index': 1},
                    'field_real_list': {'type': 'String', 'width': 19, 'index': 2},
                    'field_date': {'type': 'Date', 'index': 3},
                    'field_time': {'type': 'String', 'width': 15, 'index': 4},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 5},
                    'field_boolean': {'type': 'String', 'width': 5, 'index': 6},
                    'field_string_list': {'type': 'String', 'width': 16, 'index': 7},
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_integer_list": "[5879, 8557]",
                        "field_real": "8789.98",
                        "field_real_list": "[89798.3654, 8757.]",
                        "field_date": datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10,
                                                        microsecond=999).date(),  # 5
                        "field_time": '18:41:04',
                        "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",
                        "field_boolean": "True",
                    },
                },
                1: {
                    "attributes": {
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]",
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_binary": str(b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba'),
                        "field_boolean": "False",
                    }
                },
                2: {
                    "attributes": {
                        "field_integer_list": "[987, 2345.0]",  # good value "[987, 2345.0]"
                        "field_real": "8789",
                        "field_real_list": "[2, 5]",
                        "field_string_list": "['hi', 'mister']",
                        "field_time": "11:22:10.000999",
                        "field_binary": None,
                        "field_boolean": "1",
                    }
                }
            }
        },
    }
}

recast_field_parameters = {
    0: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer',
        "recast_to_geoformat_type": 'Real',
        "rename_to": None,
        "resize_width": 3,
        "resize_precision": 1,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Real', 'width': 3, "precision": 1, 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586.0,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    1: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer',
        "recast_to_geoformat_type": 'Real',
        "rename_to": None,
        "resize_width": 3,
        "resize_precision": 0,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Real', 'width': 3, "precision": 0, 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586.0,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    2: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 3,
        "resize_precision": 0,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'String', 'width': 3, 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": '586',
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    3: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer',
        "recast_to_geoformat_type": 'String',
        "rename_to": "field_string_2",
        "resize_width": 2,
        "resize_precision": 0,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_string_2': {'type': 'String', 'width': 2, 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_string_2": '58',
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    4: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 2,
        "resize_precision": 0,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'StringList', 'width': 2, 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": ['58'],
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    5: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer',
        "recast_to_geoformat_type": 'RealList',
        "rename_to": None,
        "resize_width": 3,
        "resize_precision": 2,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'RealList', 'width': 3, 'precision': 2, 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": [586.],
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    6: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Boolean', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": True,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    7: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer_list',
        "recast_to_geoformat_type": 'IntegerList',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    8: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer_list',
        "recast_to_geoformat_type": 'RealList',
        "rename_to": None,
        "resize_width": 6,
        "resize_precision": 2,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'RealList', 'width': 6, 'precision': 2, 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879., 8557.],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    9: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer_list',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 16,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'String', 'width': 16, 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": '[5879, 8557]',
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    10: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer_list',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 4,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'StringList', 'width': 4, 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": ['5879', '8557'],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    11: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_integer_list',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 4,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'StringList', 'width': 4, 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": ['5879', '8557'],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    12: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'Integer',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Integer', 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    13: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'IntegerList',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'IntegerList', 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": [8789],
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    14: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'RealList',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'RealList', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": [8789.],
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    15: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'String', 'width': 6, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": '8789.0',
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    16: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 4,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'String', 'width': 4, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": '8789',
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    17: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 4,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'StringList', 'width': 4, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": ['8789'],
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    18: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 4,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'StringList', 'width': 4, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": ['8789'],
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    19: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Boolean', 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": True,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    20: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Boolean', 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": True,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    21: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real_list',
        "recast_to_geoformat_type": 'IntegerList',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'IntegerList', 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real":  8789.,
                            "field_real_list": [89798, 8757],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    22: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real_list',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 24,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'String', 'width': 24, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real":  8789.,
                            "field_real_list": '[89798.3654, 8757.97568]',
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    23: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_real_list',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 10,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'StringList', 'width': 10, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes": {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real":  8789.,
                            "field_real_list": ["89798.3654", "8757.97568"],
                            "field_string": "salut",
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                    }
                }
            }
        }
    },
    24: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_string',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'StringList', "width": 5,'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string":    ["salut"],
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    25: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_string',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'Boolean', 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string":   True,
                            "field_string_list": ["bonjour", "monsieur"],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    26: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_string_list',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 23,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string':  {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'String', 'width': 23, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": "['bonjour', 'monsieur']",
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    27: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_date',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 10,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'String', "width":10, 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": str(date_value),
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    28: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_date',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 10,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'StringList', "width": 10, 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": [str(date_value)],
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    29: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_date',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Boolean', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": True,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    30: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_time',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 15,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'String', 'width': 15, 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": str(time_value),
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    31: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_time',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 15,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'StringList', 'width': 15, 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": [str(time_value)],
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    32: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_time',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": 15,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Boolean', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": True,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    33: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_datetime',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 26,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'String', 'width': 26, 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": str(date_time_value),
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    34: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_datetime',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 26,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'StringList', 'width': 26, 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": [str(date_time_value)],
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    35: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_datetime',
        "recast_to_geoformat_type": 'Date',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'Date', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value.date(),
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    36: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_datetime',
        "recast_to_geoformat_type": 'Time',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'Time', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value.time(),
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    37: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_datetime',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'Boolean', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": True,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": True
                        }
                }
            }
        }
    },
    38: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_binary',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 201,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'String', 'width': 201, 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00'.hex(),
                            "field_boolean": True
                        }
                }
            }
        }
    },
    39: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_binary',
        "recast_to_geoformat_type": 'StringList',
        "rename_to": None,
        "resize_width": 201,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'StringList', 'width': 201, 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": [b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00'.hex()],
                            "field_boolean": True
                        }
                }
            }
        }
    },
    40: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_binary',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Boolean', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": True,
                            "field_boolean": True
                        }
                }
            }
        }
    },
    41: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_boolean',
        "recast_to_geoformat_type": 'Integer',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Integer', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": 1
                        }
                }
            }
        }
    },
    42: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_boolean',
        "recast_to_geoformat_type": 'Real',
        "rename_to": None,
        "resize_width": 2,
        "resize_precision": 1,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Real', 'width': 2, 'precision': 1, 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": 1.
                        }
                }
            }
        }
    },
    43: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_boolean',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 4,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'String', 'width': 4, 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": "True"
                        }
                }
            }
        }
    },
    44: {
        "geolayer_to_recast": geolayer_attributes_only,
        "field_name_to_recast": 'field_boolean',
        "recast_to_geoformat_type": 'Binary',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Binary', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 586,
                            "field_integer_list": [5879, 8557],
                            "field_real": 8789.,
                            "field_real_list": [89798.3654, 8757.97568],
                            "field_string": "salut",
                            "field_string_list": ['bonjour', 'monsieur'],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                            "field_boolean": b'\x00'
                        }
                }
            }
        }
    },
    45: {
        "geolayer_to_recast": geolayer_attributes_only_boolean_false,
        "field_name_to_recast": 'field_integer',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Boolean', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": False,
                            "field_integer_list": [],
                            "field_real": 0.,
                            "field_real_list": [],
                            "field_string": "False",
                            "field_string_list": [],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'',
                            "field_boolean": False
                        }
                }
            }
        }
    },
    46: {
        "geolayer_to_recast": geolayer_attributes_only_boolean_false,
        "field_name_to_recast": 'field_real',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Boolean', 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 0,
                            "field_integer_list": [],
                            "field_real": False,
                            "field_real_list": [],
                            "field_string": "False",
                            "field_string_list": [],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'',
                            "field_boolean": False
                        }
                }
            }
        }
    },
    47: {
        "geolayer_to_recast": geolayer_attributes_only_boolean_false,
        "field_name_to_recast": 'field_string',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'Boolean', 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Binary', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 0,
                            "field_integer_list": [],
                            "field_real": 0.,
                            "field_real_list": [],
                            "field_string": False,
                            "field_string_list": [],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": b'',
                            "field_boolean": False
                        }
                }
            }
        }
    },
    48: {
        "geolayer_to_recast": geolayer_attributes_only_boolean_false,
        "field_name_to_recast": 'field_binary',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 5},
                    'field_date': {'type': 'Date', 'index': 6},
                    'field_time': {'type': 'Time', 'index': 7},
                    'field_datetime': {'type': 'DateTime', 'index': 8},
                    'field_binary': {'type': 'Boolean', 'index': 9},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 0,
                            "field_integer_list": [],
                            "field_real": 0.,
                            "field_real_list": [],
                            "field_string": "False",
                            "field_string_list": [],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": False,
                            "field_boolean": False
                        }
                }
            }
        }
    },
    49: {
        "geolayer_to_recast": geolayer_attributes_only_boolean_false,
        "field_name_to_recast": 'field_binary',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": 2,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 3},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 4},
                    'field_string': {'type': 'String', 'width': 5, 'index': 5},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 6},
                    'field_date': {'type': 'Date', 'index': 7},
                    'field_time': {'type': 'Time', 'index': 8},
                    'field_datetime': {'type': 'DateTime', 'index': 9},
                    'field_binary': {'type': 'Boolean', 'index': 2},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 0,
                            "field_integer_list": [],
                            "field_real": 0.,
                            "field_real_list": [],
                            "field_string": "False",
                            "field_string_list": [],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary": False,
                            "field_boolean": False
                        }
                }
            }
        }
    },
    50: {
        "geolayer_to_recast": geolayer_attributes_only_boolean_false,
        "field_name_to_recast": 'field_binary',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": 'field_binary_to_bool',
        "resize_width": None,
        "resize_precision": None,
        "reindex": 5,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 6},
                    'field_date': {'type': 'Date', 'index': 7},
                    'field_time': {'type': 'Time', 'index': 8},
                    'field_datetime': {'type': 'DateTime', 'index': 9},
                    'field_binary_to_bool': {'type': 'Boolean', 'index': 5},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 0,
                            "field_integer_list": [],
                            "field_real": 0.,
                            "field_real_list": [],
                            "field_string": "False",
                            "field_string_list": [],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary_to_bool": False,
                            "field_boolean": False
                        }
                }
            }
        }
    },
    51: {
        "geolayer_to_recast": geolayer_attributes_only_boolean_false,
        "field_name_to_recast": 'field_binary',
        "recast_to_geoformat_type": 'Boolean',
        "rename_to": 'field_binary_to_bool',
        "resize_width": None,
        "resize_precision": None,
        "reindex": 5,
        "return_value": {
            'metadata': {
                'name': 'attributes_only',
                'fields': {
                    'field_integer': {'type': 'Integer', 'index': 0},
                    'field_integer_list': {'type': 'IntegerList', 'index': 1},
                    'field_real': {'type': 'Real', 'width': 6, 'precision': 0, 'index': 2},
                    'field_real_list': {'type': 'RealList', 'width': 10, 'precision': 5, 'index': 3},
                    'field_string': {'type': 'String', 'width': 5, 'index': 4},
                    'field_string_list': {'type': 'StringList', 'width': 8, 'index': 6},
                    'field_date': {'type': 'Date', 'index': 7},
                    'field_time': {'type': 'Time', 'index': 8},
                    'field_datetime': {'type': 'DateTime', 'index': 9},
                    'field_binary_to_bool': {'type': 'Boolean', 'index': 5},
                    'field_boolean': {'type': 'Boolean', 'index': 10}
                }
            },
            'features': {
                0: {
                    "attributes":
                        {
                            "field_integer": 0,
                            "field_integer_list": [],
                            "field_real": 0.,
                            "field_real_list": [],
                            "field_string": "False",
                            "field_string_list": [],
                            "field_none": None,
                            "field_date": date_value,
                            "field_time": time_value,
                            "field_datetime": date_time_value,
                            "field_binary_to_bool": False,
                            "field_boolean": False
                        }
                }
            }
        }
    },
    52: {
        "geolayer_to_recast": geolayer_fields_with_bytes_values,
        "field_name_to_recast": 'field_hexa_a',
        "recast_to_geoformat_type": 'Binary',
        "rename_to": None,
        "resize_width": None,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            "metadata": {
                "name": "bytes_values",
                "fields": {
                    'field_bytes': {'type': 'Binary', 'index': 0},
                     'field_hexa_a': {'type': 'Binary', 'index': 1},
                     'field_hexa_b': {'type': 'String', 'width': 1116, 'index': 2},
                     'field_bytes_hexa_a': {'type': 'String', 'width': 1647, 'index': 3},
                     'field_bytes_hexa_b': {'type': 'String', 'width': 1116, 'index': 4}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_bytes": POINT_WKB_BIG_ENDIAN,
                        "field_hexa_a": None,
                        "field_hexa_b": POINT_WKB_HEX_BIG_ENDIAN,
                        "field_bytes_hexa_a": POINT_WKB_HEX_BIG_ENDIAN,
                        "field_bytes_hexa_b": "hello world"
                    }
                },
                1: {
                    "attributes": {
                        "field_bytes": None,
                        "field_hexa_a": bytes.fromhex(POINT_WKB_HEX_BIG_ENDIAN),
                        "field_hexa_b": 'hello world',
                        "field_bytes_hexa_a": None,
                        "field_bytes_hexa_b": POINT_WKB_BIG_ENDIAN.hex()
                    }
                },
                2: {
                    "attributes": {
                        "field_bytes": GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
                        "field_hexa_a": bytes.fromhex(GEOMETRYCOLLECTION_WKB_HEX_BIG_ENDIAN),
                        "field_hexa_b": GEOMETRYCOLLECTION_WKB_HEX_BIG_ENDIAN,
                        "field_bytes_hexa_a": GEOMETRYCOLLECTION_WKB_BIG_ENDIAN.hex(),
                        "field_bytes_hexa_b": GEOMETRYCOLLECTION_WKB_HEX_BIG_ENDIAN
                    }
                },
            }
        }
    },
    53: {
        "geolayer_to_recast": geolayer_fields_with_bytes_values_forced,
        "field_name_to_recast": 'field_bytes_hexa_a',
        "recast_to_geoformat_type": 'String',
        "rename_to": None,
        "resize_width": 1647,
        "resize_precision": None,
        "reindex": None,
        "return_value": {
            "metadata": {
                "name": "bytes_values",
                "fields": {
                    'field_bytes': {'type': 'Binary', 'index': 0},
                     'field_hexa_a': {'type': 'Binary', 'index': 1},
                     'field_hexa_b': {'type': 'String', 'width': 1116, 'index': 2},
                     'field_bytes_hexa_a': {'type': 'String', 'width': 1647, 'index': 3},
                     'field_bytes_hexa_b':  {'type': 'String', 'width': 1116, 'index': 4}
                }
            },
            "features": {
                0: {
                    "attributes": {
                        "field_bytes": POINT_WKB_BIG_ENDIAN,
                        "field_hexa_a": None,
                        "field_hexa_b": POINT_WKB_HEX_BIG_ENDIAN,
                        "field_bytes_hexa_a": POINT_WKB_HEX_BIG_ENDIAN,
                        "field_bytes_hexa_b": "hello world"
                    }
                },
                1: {
                    "attributes": {
                        "field_bytes": None,
                        "field_hexa_a": bytes.fromhex(POINT_WKB_HEX_BIG_ENDIAN),
                        "field_hexa_b": 'hello world',
                        "field_bytes_hexa_a": None,
                        "field_bytes_hexa_b": POINT_WKB_BIG_ENDIAN.hex()
                    }
                },
                2: {
                    "attributes": {
                        "field_bytes": GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
                        "field_hexa_a": bytes.fromhex(GEOMETRYCOLLECTION_WKB_HEX_BIG_ENDIAN),
                        "field_hexa_b": GEOMETRYCOLLECTION_WKB_HEX_BIG_ENDIAN,
                        "field_bytes_hexa_a": GEOMETRYCOLLECTION_WKB_BIG_ENDIAN.hex(),
                        "field_bytes_hexa_b": GEOMETRYCOLLECTION_WKB_HEX_BIG_ENDIAN
                    }
                },
            }
        }
    }
}


def test_all():
    # features_geometry_ref_scan
    print(test_function(features_geometry_ref_scan, features_geometry_ref_scan_parameters))

    # geometries_scan_to_metadata
    print(test_function(geometries_scan_to_metadata, geometries_scan_to_metadata_parameters))

    # features_fields_type_scan
    print(test_function(features_fields_type_scan, features_fields_type_scan_parameters))

    # update_field_index
    print(test_function(update_field_index, update_field_index_parameters))

    # reorder_metadata_field_index_after_field_drop
    print(test_function(
        reorder_metadata_field_index_after_field_drop,
        reorder_metadata_field_index_after_field_drop_parameters
    )
          )

    # fields_scan_to_fields_metadata
    print(test_function(fields_scan_to_fields_metadata, fields_scan_to_fields_metadata_parameters))

    # feature_list_to_geolayer
    print(test_function(feature_list_to_geolayer, feature_list_to_geolayer_parameters))

    # drop_field
    print(test_function(drop_field, drop_field_parameters))

    # recast_fields
    print(test_function(recast_field, recast_field_parameters))


if __name__ == '__main__':
    test_all()