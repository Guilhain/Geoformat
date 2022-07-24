import copy

from test_all import test_function

from geoformat.conf.error_messages import (
    field_missing,
    field_exists,
    field_type_not_valid,
    field_width_not_valid,
    field_precision_not_valid,
    variable_must_be_int
)

from geoformat.conf.fields_variable import field_type_set

from geoformat.manipulation.metadata_manipulation import (
    drop_field_in_metadata,
    drop_field_that_not_exists_in_metadata,
    reorder_metadata_field_index_after_field_drop,
    rename_field_in_metadata,
    create_field_in_metadata
)
from tests.data.metadata import (
    metadata_attributes_to_force_in_str,
    metadata_attributes_only,
    metadata_fr_dept_geometry_only
)

reorder_metadata_field_index_after_field_drop_parameters = {
    0: {
        "fields_metadata": {"NOM_DEPT": {"type": "String", "width": 10, "index": 1}},
        "reorder_field_index": 0,
        "return_value": {"NOM_DEPT": {"type": "String", "width": 10, "index": 0}},
    },
    1: {
        "fields_metadata": {"CODE_DEPT": {"type": "String", "width": 2, "index": 0}},
        "reorder_field_index": 1,
        "return_value": {"CODE_DEPT": {"type": "String", "width": 2, "index": 0}},
    },
    2: {
        "fields_metadata": {
            "field_integer": {"type": "Integer", "index": 0},
            "field_integer_list": {"type": "IntegerList", "index": 1},
            "field_real": {"type": "Real", "width": 6, "precision": 0, "index": 2},
            "field_real_list": {
                "type": "RealList",
                "width": 10,
                "precision": 5,
                "index": 3,
            },
            "field_date": {"type": "Date", "index": 6},
            "field_time": {"type": "Time", "index": 7},
            "field_datetime": {"type": "DateTime", "index": 8},
            "field_binary": {"type": "Binary", "index": 9},
            "field_boolean": {"type": "Boolean", "index": 10},
        },
        "reorder_field_index": [4, 5],
        "return_value": {
            "field_integer": {"type": "Integer", "index": 0},
            "field_integer_list": {"type": "IntegerList", "index": 1},
            "field_real": {"type": "Real", "width": 6, "precision": 0, "index": 2},
            "field_real_list": {
                "type": "RealList",
                "width": 10,
                "precision": 5,
                "index": 3,
            },
            "field_date": {"type": "Date", "index": 4},
            "field_time": {"type": "Time", "index": 5},
            "field_datetime": {"type": "DateTime", "index": 6},
            "field_binary": {"type": "Binary", "index": 7},
            "field_boolean": {"type": "Boolean", "index": 8},
        },
    },
    3: {
        "fields_metadata": {
            "field_real": {"type": "Real", "width": 6, "precision": 0, "index": 2},
            "field_real_list": {
                "type": "RealList",
                "width": 10,
                "precision": 5,
                "index": 3,
            },
            "field_string": {"type": "String", "width": 5, "index": 4},
            "field_string_list": {"type": "StringList", "width": 8, "index": 5},
            "field_date": {"type": "Date", "index": 6},
            "field_time": {"type": "Time", "index": 7},
            "field_datetime": {"type": "DateTime", "index": 8},
            "field_binary": {"type": "Binary", "index": 9},
            "field_boolean": {"type": "Boolean", "index": 10},
        },
        "reorder_field_index": [0, 1],
        "return_value": {
            "field_real": {"type": "Real", "width": 6, "precision": 0, "index": 0},
            "field_real_list": {
                "type": "RealList",
                "width": 10,
                "precision": 5,
                "index": 1,
            },
            "field_string": {"type": "String", "width": 5, "index": 2},
            "field_string_list": {"type": "StringList", "width": 8, "index": 3},
            "field_date": {"type": "Date", "index": 4},
            "field_time": {"type": "Time", "index": 5},
            "field_datetime": {"type": "DateTime", "index": 6},
            "field_binary": {"type": "Binary", "index": 7},
            "field_boolean": {"type": "Boolean", "index": 8},
        },
    },
    4: {
        "fields_metadata": {
            "field_integer": {"type": "Integer", "index": 0},
            "field_integer_list": {"type": "IntegerList", "index": 1},
            "field_real": {"type": "Real", "width": 6, "precision": 0, "index": 2},
            "field_real_list": {
                "type": "RealList",
                "width": 10,
                "precision": 5,
                "index": 3,
            },
            "field_string": {"type": "String", "width": 5, "index": 4},
            "field_string_list": {"type": "StringList", "width": 8, "index": 5},
            "field_date": {"type": "Date", "index": 6},
            "field_time": {"type": "Time", "index": 7},
        },
        "reorder_field_index": [8, 9, 10],
        "return_value": {
            "field_integer": {"type": "Integer", "index": 0},
            "field_integer_list": {"type": "IntegerList", "index": 1},
            "field_real": {"type": "Real", "width": 6, "precision": 0, "index": 2},
            "field_real_list": {
                "type": "RealList",
                "width": 10,
                "precision": 5,
                "index": 3,
            },
            "field_string": {"type": "String", "width": 5, "index": 4},
            "field_string_list": {"type": "StringList", "width": 8, "index": 5},
            "field_date": {"type": "Date", "index": 6},
            "field_time": {"type": "Time", "index": 7},
        },
    },
}

drop_field_in_metadata_parameters = {
    0: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name_or_field_name_list": "field_integer",
        "return_value": {
            "name": "attributes_to_force_only_forced",
            "fields": {
                "field_integer_list": {"type": "String", "width": 13, "index": 0},
                "field_real": {"type": "String", "width": 7, "index": 1},
                "field_real_list": {"type": "String", "width": 19, "index": 2},
                "field_string": {"type": "String", "width": 26, "index": 3},
                "field_date": {"type": "Date", "index": 4},
                "field_time": {"type": "String", "width": 15, "index": 5},
                "field_binary": {"type": "String", "width": 201, "index": 6},
                "field_boolean": {"type": "String", "width": 5, "index": 7},
                "field_string_list": {"type": "String", "width": 16, "index": 8},
                "field_datetime": {"type": "DateTime", "index": 9},
            },
        },
    },
    1: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name_or_field_name_list": "field_datetime",
        "return_value": {
            "name": "attributes_to_force_only_forced",
            "fields": {
                "field_integer": {
                    "type": "Real",
                    "width": 9,
                    "precision": 5,
                    "index": 0,
                },
                "field_integer_list": {"type": "String", "width": 13, "index": 1},
                "field_real": {"type": "String", "width": 7, "index": 2},
                "field_real_list": {"type": "String", "width": 19, "index": 3},
                "field_string": {"type": "String", "width": 26, "index": 4},
                "field_date": {"type": "Date", "index": 5},
                "field_time": {"type": "String", "width": 15, "index": 6},
                "field_binary": {"type": "String", "width": 201, "index": 7},
                "field_boolean": {"type": "String", "width": 5, "index": 8},
                "field_string_list": {"type": "String", "width": 16, "index": 9},
            },
        },
    },
    2: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name_or_field_name_list": "field_string",
        "return_value": {
            "name": "attributes_to_force_only_forced",
            "fields": {
                "field_integer": {
                    "type": "Real",
                    "width": 9,
                    "precision": 5,
                    "index": 0,
                },
                "field_integer_list": {"type": "String", "width": 13, "index": 1},
                "field_real": {"type": "String", "width": 7, "index": 2},
                "field_real_list": {"type": "String", "width": 19, "index": 3},
                "field_date": {"type": "Date", "index": 4},
                "field_time": {"type": "String", "width": 15, "index": 5},
                "field_binary": {"type": "String", "width": 201, "index": 6},
                "field_boolean": {"type": "String", "width": 5, "index": 7},
                "field_string_list": {"type": "String", "width": 16, "index": 8},
                "field_datetime": {"type": "DateTime", "index": 9},
            },
        },
    },
    3: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name_or_field_name_list": [
            "field_datetime",
            "field_string",
            "field_integer",
        ],
        "return_value": {
            "name": "attributes_to_force_only_forced",
            "fields": {
                "field_integer_list": {"type": "String", "width": 13, "index": 0},
                "field_real": {"type": "String", "width": 7, "index": 1},
                "field_real_list": {"type": "String", "width": 19, "index": 2},
                "field_date": {"type": "Date", "index": 3},
                "field_time": {"type": "String", "width": 15, "index": 4},
                "field_binary": {"type": "String", "width": 201, "index": 5},
                "field_boolean": {"type": "String", "width": 5, "index": 6},
                "field_string_list": {"type": "String", "width": 16, "index": 7},
            },
        },
    },
    4: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name_or_field_name_list": [
            "field_string_list",
            "field_binary",
            "field_time",
            "field_boolean",
            "field_integer_list",
            "field_datetime",
            "field_real",
            "field_string",
            "field_integer",
            "field_real_list",
            "field_date",
        ],
        "return_value": {"name": "attributes_to_force_only_forced"},
    },
}

drop_field_that_not_exists_in_metadata_parameters = {
    0: {
        "metadata": metadata_attributes_to_force_in_str,
        "not_deleting_field_name_or_field_name_list": [
            "field_integer_list",
            "field_real",
            "field_real_list",
            "field_string",
            "field_date",
            "field_time",
            "field_binary",
            "field_boolean",
            "field_string_list",
            "field_datetime",
        ],
        "return_value": {
            "name": "attributes_to_force_only_forced",
            "fields": {
                "field_integer_list": {"type": "String", "width": 13, "index": 0},
                "field_real": {"type": "String", "width": 7, "index": 1},
                "field_real_list": {"type": "String", "width": 19, "index": 2},
                "field_string": {"type": "String", "width": 26, "index": 3},
                "field_date": {"type": "Date", "index": 4},
                "field_time": {"type": "String", "width": 15, "index": 5},
                "field_binary": {"type": "String", "width": 201, "index": 6},
                "field_boolean": {"type": "String", "width": 5, "index": 7},
                "field_string_list": {"type": "String", "width": 16, "index": 8},
                "field_datetime": {"type": "DateTime", "index": 9},
            },
        },
    },
    1: {
        "metadata": metadata_attributes_to_force_in_str,
        "not_deleting_field_name_or_field_name_list": [
            "field_integer",
            "field_integer_list",
            "field_real",
            "field_real_list",
            "field_string",
            "field_date",
            "field_time",
            "field_binary",
            "field_boolean",
            "field_string_list",
        ],
        "return_value": {
            "name": "attributes_to_force_only_forced",
            "fields": {
                "field_integer": {
                    "type": "Real",
                    "width": 9,
                    "precision": 5,
                    "index": 0,
                },
                "field_integer_list": {"type": "String", "width": 13, "index": 1},
                "field_real": {"type": "String", "width": 7, "index": 2},
                "field_real_list": {"type": "String", "width": 19, "index": 3},
                "field_string": {"type": "String", "width": 26, "index": 4},
                "field_date": {"type": "Date", "index": 5},
                "field_time": {"type": "String", "width": 15, "index": 6},
                "field_binary": {"type": "String", "width": 201, "index": 7},
                "field_boolean": {"type": "String", "width": 5, "index": 8},
                "field_string_list": {"type": "String", "width": 16, "index": 9},
            },
        },
    },
    2: {
        "metadata": metadata_attributes_to_force_in_str,
        "not_deleting_field_name_or_field_name_list": [
            "field_integer",
            "field_integer_list",
            "field_real",
            "field_real_list",
            "field_date",
            "field_time",
            "field_binary",
            "field_boolean",
            "field_string_list",
            "field_datetime",
        ],
        "return_value": {
            "name": "attributes_to_force_only_forced",
            "fields": {
                "field_integer": {
                    "type": "Real",
                    "width": 9,
                    "precision": 5,
                    "index": 0,
                },
                "field_integer_list": {"type": "String", "width": 13, "index": 1},
                "field_real": {"type": "String", "width": 7, "index": 2},
                "field_real_list": {"type": "String", "width": 19, "index": 3},
                "field_date": {"type": "Date", "index": 4},
                "field_time": {"type": "String", "width": 15, "index": 5},
                "field_binary": {"type": "String", "width": 201, "index": 6},
                "field_boolean": {"type": "String", "width": 5, "index": 7},
                "field_string_list": {"type": "String", "width": 16, "index": 8},
                "field_datetime": {"type": "DateTime", "index": 9},
            },
        },
    },
    3: {
        "metadata": metadata_attributes_to_force_in_str,
        "not_deleting_field_name_or_field_name_list": [
            "field_integer_list",
            "field_real",
            "field_real_list",
            "field_date",
            "field_time",
            "field_binary",
            "field_boolean",
            "field_string_list",
        ],
        "return_value": {
            "name": "attributes_to_force_only_forced",
            "fields": {
                "field_integer_list": {"type": "String", "width": 13, "index": 0},
                "field_real": {"type": "String", "width": 7, "index": 1},
                "field_real_list": {"type": "String", "width": 19, "index": 2},
                "field_date": {"type": "Date", "index": 3},
                "field_time": {"type": "String", "width": 15, "index": 4},
                "field_binary": {"type": "String", "width": 201, "index": 5},
                "field_boolean": {"type": "String", "width": 5, "index": 6},
                "field_string_list": {"type": "String", "width": 16, "index": 7},
            },
        },
    },
    4: {
        "metadata": metadata_attributes_to_force_in_str,
        "not_deleting_field_name_or_field_name_list": [],
        "return_value": {"name": "attributes_to_force_only_forced"},
    },
}

rename_field_in_metadata_parameters = {
    0: {
        "metadata": metadata_attributes_only,
        "old_field_name": "field_string",
        "new_field_name": "string",
        "return_value": {
            "name": "attributes_only",
            "fields": {
                "field_integer": {"type": "Integer", "index": 0},
                "field_integer_list": {"type": "IntegerList", "index": 1},
                "field_real": {"type": "Real", "width": 9, "precision": 5, "index": 2},
                "field_real_list": {
                    "type": "RealList",
                    "width": 10,
                    "precision": 5,
                    "index": 3,
                },
                "field_string_list": {"type": "StringList", "width": 8, "index": 5},
                "field_date": {"type": "Date", "index": 6},
                "field_time": {"type": "Time", "index": 7},
                "field_datetime": {"type": "DateTime", "index": 8},
                "field_binary": {"type": "Binary", "index": 9},
                "field_boolean": {"type": "Boolean", "index": 10},
                "string": {"type": "String", "width": 5, "index": 4},
            },
        },
    },
    1: {
        "metadata": metadata_attributes_only,
        "old_field_name": "field_foo",
        "new_field_name": "string",
        "return_value": field_missing.format(field_name="field_foo")
    },
    2: {
        "metadata": metadata_attributes_only,
        "old_field_name": "field_binary",
        "new_field_name": "field_string",
        "return_value": field_exists.format(field_name="field_string")
    }
}

create_field_in_metadata_parameters = {
    0: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name": 'field_string',
        "field_type": 'int',
        "field_width": None,
        "field_precision": None,
        "return_value": field_exists.format(field_name='field_string')
    },
    1: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name": 'foo',
        "field_type": 'int',
        "field_width": None,
        "field_precision": None,
        "return_value": field_type_not_valid.format(field_type='int', field_type_list=str(sorted(list(field_type_set))))
    },
    2: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name": 'foo',
        "field_type": 'Real',
        "field_width": None,
        "field_precision": None,
        "return_value": field_width_not_valid.format(field_name='foo')
    },
    3: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name": 'foo',
        "field_type": 'Real',
        "field_width": 'bar',
        "field_precision": None,
        "return_value": variable_must_be_int.format(variable_name='field_width')
    },
    4: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name": 'foo',
        "field_type": 'Real',
        "field_width": 5,
        "field_precision": None,
        "return_value": field_precision_not_valid.format(field_name='foo')
    },
    5: {
        "metadata": metadata_attributes_to_force_in_str,
        "field_name": 'foo',
        "field_type": 'Real',
        "field_width": 5,
        "field_precision": 'deux',
        "return_value": variable_must_be_int.format(variable_name='field_precision')
    },
    6: {
        "metadata": copy.deepcopy(metadata_attributes_to_force_in_str),
        "field_name": 'foo',
        "field_type": 'Integer',
        "field_width": None,
        "field_precision": None,
        "return_value":  {'name': 'attributes_to_force_only_forced', 'fields': {'field_integer': {'type': 'Real', 'width': 9, 'precision': 5, 'index': 0}, 'field_integer_list': {'type': 'String', 'width': 13, 'index': 1}, 'field_real': {'type': 'String', 'width': 7, 'index': 2}, 'field_real_list': {'type': 'String', 'width': 19, 'index': 3}, 'field_string': {'type': 'String', 'width': 26, 'index': 4}, 'field_date': {'type': 'Date', 'index': 5}, 'field_time': {'type': 'String', 'width': 15, 'index': 6}, 'field_binary': {'type': 'String', 'width': 201, 'index': 7}, 'field_boolean': {'type': 'String', 'width': 5, 'index': 8}, 'field_string_list': {'type': 'String', 'width': 16, 'index': 9}, 'field_datetime': {'type': 'DateTime', 'index': 10}, 'foo': {'type': 'Integer', 'index': 11}}}
    },
    7: {
        "metadata": copy.deepcopy(metadata_attributes_to_force_in_str),
        "field_name": 'foo',
        "field_type": 'Integer',
        "field_width": 10,
        "field_precision": 2,
        "return_value":  {'name': 'attributes_to_force_only_forced', 'fields': {'field_integer': {'type': 'Real', 'width': 9, 'precision': 5, 'index': 0}, 'field_integer_list': {'type': 'String', 'width': 13, 'index': 1}, 'field_real': {'type': 'String', 'width': 7, 'index': 2}, 'field_real_list': {'type': 'String', 'width': 19, 'index': 3}, 'field_string': {'type': 'String', 'width': 26, 'index': 4}, 'field_date': {'type': 'Date', 'index': 5}, 'field_time': {'type': 'String', 'width': 15, 'index': 6}, 'field_binary': {'type': 'String', 'width': 201, 'index': 7}, 'field_boolean': {'type': 'String', 'width': 5, 'index': 8}, 'field_string_list': {'type': 'String', 'width': 16, 'index': 9}, 'field_datetime': {'type': 'DateTime', 'index': 10}, 'foo': {'type': 'Integer', 'index': 11}}}
    },
    8: {
        "metadata": copy.deepcopy(metadata_fr_dept_geometry_only),
        "field_name": 'foo',
        "field_type": 'Integer',
        "field_width": 10,
        "field_precision": 2,
        "return_value":  {'name': 'FRANCE_DPT_GENERALIZE_LAMB93_ROUND_GEOMETRY_ONLY', 'geometry_ref': {'type': {'Polygon', 'MultiPolygon'}, 'extent': (124277.0, 6050136.0, 1242213.0, 7110430.0), 'crs': 2154}, 'fields': {'foo': {'type': 'Integer', 'index': 0}}}
    }
}


def test_all():
    # drop_field_in_metadata
    print(test_function(drop_field_in_metadata, drop_field_in_metadata_parameters))

    # drop_field_that_not_exists_in_metadata
    print(
        test_function(
            drop_field_that_not_exists_in_metadata,
            drop_field_that_not_exists_in_metadata_parameters,
        )
    )

    # reorder_metadata_field_index_after_field_drop
    print(
        test_function(
            reorder_metadata_field_index_after_field_drop,
            reorder_metadata_field_index_after_field_drop_parameters,
        )
    )

    # rename_field_in_metadata_parameters
    print(test_function(rename_field_in_metadata, rename_field_in_metadata_parameters))

    # create_field_in_metadata
    print(test_function(create_field_in_metadata, create_field_in_metadata_parameters))

if __name__ == "__main__":

    test_all()