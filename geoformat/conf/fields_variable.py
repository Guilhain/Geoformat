import datetime

geoformat_field_type_to_python_type = {
    'Integer': int,
    'IntegerList': (int, list),
    'Real': float,
    'RealList': (float, list),
    'String': str,
    'StringList': (str, list),
    'Binary': bytes,
    'Date': datetime.date,
    'Time': datetime.time,
    'DateTime': datetime.datetime,
    'Boolean': bool
}

geoformat_field_type_to_postgresql_type = {
    "Integer": "integer",
    "IntegerList": "integer[]",
    "Real": "numeric",
    "RealList": "numeric[]",
    "String": "character varying",
    "StringList": "character varying[]",
    "Binary": "bytea",
    "Date": "date",
    "Time": "time",
    "DateTime": "timestamp",
    "Boolean": "boolean",
}

geoformat_field_type_to_geojson_field_type = {
    "Binary": str,
    "Date": str,
    "Time": str,
    "DateTime": str,
}

"""

    "C": Characters, text.
    "N": Numbers, with or without decimals.
    "F": Floats (same as "N").
    "L": Logical, for boolean True/False values.
    "D": Dates.
    "M": Memo, has no meaning within a GIS and is part of the xbase spec instead.

"""

shapefile_max_width = 250
geoformat_field_type_to_shapefile_field_type = {
    "Integer": "N",
    "IntegerList": None,
    "Real": "N",
    "RealList": None,
    "String": "C",
    "StringList": None,
    "Binary": None,
    "Date": "D",
    "Time": "C",
    "DateTime": "C",
    "Boolean": "L",
}

shapefile_driver_function_dict = {
    "driver_formating": {
        "geometry_mapping": {
            "Point": 'Point',
            "LineString": 'LineString',
            "Polygon": "Polygon",
            "MultiPoint": "MultiPoint",
            "MultiLineString": "LineString",
            "MultiPolygon": "Polygon",
            "GeometryCollection": "SPLIT_BY_GEOMETRY_TYPE"
        },
        "geometry_type": {
            None: 0,
            "Point": 1,
            "LineString": 3,
            "MultiLineString": 3,
            "Polygon": 5,
            "MultiPolygon": 5,
            "MultiPoint": 8,
        },
        "field_recast": True,
        "format_field_type": {
            "IntegerList": str,
            "RealList": str,
            "StringList": str,
            "Time": str,
            "DateTime": str,
            "Binary": str,
        },
        "field_type_necessary_metadata": {
            "C": {"width"},
            "N": {"width", "precision"},
            "F": {"width", "precision"},
            "L": None,
            "D": None,
        },
        "format_feature_data": {
            "D": {
                "module": "geoformat",
                "function_name": "format_datetime_object_to_str_value",
                "need_parameters_name": "datetime_value",
                "default_parameters": {"format": ["year", "month", "day"]},
            }
        }
    },
    "layer_creator": {
        "create_layer": {
            "module": "shapefile",
            "function_name": "Writer",
            "need_parameters": {"target": "PATH", "shapeType": "OUTPUT_GEOMETRY_TYPE"},
            "default_parameters": {"autoBalance": False},
        },
        "create_field": {
            "function_name": "field",
            "module":  "create_layer",
            "method_child_from": "create_layer",
            "need_parameters_name":  {
                'name': 'field_name',
                'fieldType': 'type',
                'size': "width",
                'decimal': 'precision'},
            "default_field": {"id": {"type": 'Integer'}}
        },
        "create_feature_attributes": {
            "function_name": "record",
            "module": "create_layer",
            "need_parameters_name": "recordList",   # we can use recordDict too
            "method_child_from": "create_layer"
        },
        "create_feature_geometry": {
            "function_name": "shape",
            "need_parameters_name": "recordList",   # we can use recordDict too
            "method_child_from": "create_layer"
        },
    }
}

# all in str except String itself
geoformat_field_type_to_csv_field_type = {
    'Integer': str,
    'IntegerList': str,
    'Real': str,
    'RealList': str,
    'StringList': str,
    'Binary': str,
    'Date': str,
    'Time': str,
    'DateTime': str,
    'Boolean': str
}

python_type_to_geoformat_field_type = {
    str: "String",
    (str, list): "StringList",
    float: "Real",
    (float, list): "RealList",
    int: "Integer",
    (int, list): "IntegerList",
    datetime.date: "Date",
    datetime.time: "Time",
    datetime.datetime: "DateTime",
    bytes: "Binary",
    bool: "Boolean",
}

python_type_to_field_type = {
    str: 'String',
    (str, list): 'StringList',
    float: 'Real',
    (float, list): 'RealList',
    int: 'Integer',
    (int, list): 'IntegerList',
    datetime.date: 'Date',
    datetime.time: 'Time',
    datetime.datetime: 'DateTime',
    bytes: 'Binary',
    bool: 'Boolean',
}

recast_black_list = {
    'Integer': {'Binary', 'Date', 'Time', 'DateTime'},
    'IntegerList': {'Real', 'Integer', 'Binary', 'Date', 'Time', 'DateTime', 'Boolean'},
    'Real': {'Binary', 'Date', 'Time', 'DateTime'},
    'RealList': {'Integer', 'Real', 'Binary', 'Date', 'Time', 'DateTime', 'Boolean'},
    'String': {'Date', 'Time', 'DateTime'},
    'StringList': {'Integer', 'Real', 'Binary', 'Date', 'Time', 'DateTime', 'Boolean'},
    'Date': {'Integer', 'IntegerList', 'Real', 'RealList', 'Binary', 'Time', 'DateTime'},
    'Time': {'Integer', 'IntegerList', 'Real', 'RealList', 'Binary', 'Date', 'DateTime'},
    'DateTime': {'Integer', 'IntegerList', 'Real', 'RealList', 'Binary'},
    'Binary': {'Integer', 'IntegerList', 'Real', 'RealList', 'Date', 'Time', 'DateTime'},
    'Boolean': {'IntegerList', 'RealList', 'StringList', 'Date', 'Time', 'DateTime'}
}
ogr_cod_field_type_to_geoformat_field_type = {
    0: 'Integer',
    1: 'IntegerList',
    2: 'Real',
    3: 'RealList',
    4: 'String',
    5: 'StringList',
    6: 'String',  # WideString
    7: 'StringList',  # WideStringList
    8: 'Binary',
    9: 'Date',
    10: 'Time',
    11: 'DateTime'
}

field_type_set = {'Integer', 'IntegerList', 'Real','RealList', 'String', 'StringList', 'Binary', 'Date', 'Time', 'DateTime', 'Boolean'}
field_metadata_width_required = {'Real', 'RealList', 'String', 'StringList'}
field_metadata_precision_required = {'Real', 'RealList'}
none_value_pattern = {None}

