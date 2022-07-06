from test_all import test_function

from geoformat.conf.error_messages import (
    variable_wrong_formatting,
    field_exists
)


from geoformat.processing.data.join.merge_metadata import merge_metadata

from tests.data.metadata import (
    metadata_fr_dept_data_and_geometry,
    metadata_fr_dept_data_only,
    metadata_fr_dept_geometry_only
)

merge_metadata_parameters = {
    0: {
        "metadata_a": metadata_fr_dept_data_and_geometry,
        "metadata_b": metadata_fr_dept_data_and_geometry,
        "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_a",
        "rename_geolayer_field": "auto",
        "return_value": {'metadata': {'name': 'merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY', 'fields': {'CODE_DEPT': {'type': 'String', 'width': 2, 'index': 0}, 'NOM_DEPT': {'type': 'String', 'width': 23, 'index': 1}, 'CODE_DEPT1': {'type': 'String', 'width': 2, 'index': 2}, 'NOM_DEPT1': {'type': 'String', 'width': 23, 'index': 3}}, 'geometry_ref': {'type': {'Polygon', 'MultiPolygon'}, 'crs': 2154}}, 'fields_correspondance': {'metadata_b': {'CODE_DEPT': 'CODE_DEPT1', 'NOM_DEPT': 'NOM_DEPT1'}}}
    },
    1: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_and_geometry,
        "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_a",
        "rename_geolayer_field": "auto",
        "return_value": {'metadata': {'name': 'merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY', 'fields': {'CODE_DEPT': {'type': 'String', 'width': 2, 'index': 0}, 'NOM_DEPT': {'type': 'String', 'width': 23, 'index': 1}, 'CODE_DEPT1': {'type': 'String', 'width': 2, 'index': 2}, 'NOM_DEPT1': {'type': 'String', 'width': 23, 'index': 3}}}, 'fields_correspondance': {'metadata_b': {'CODE_DEPT': 'CODE_DEPT1', 'NOM_DEPT': 'NOM_DEPT1'}}}
    },
    2: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_and_geometry,
        "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_a",
        "rename_geolayer_field": "auto",
        "return_value": {'metadata': {'name': 'merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY', 'fields': {'CODE_DEPT': {'type': 'String', 'width': 2, 'index': 0}, 'NOM_DEPT': {'type': 'String', 'width': 23, 'index': 1}, 'CODE_DEPT1': {'type': 'String', 'width': 2, 'index': 2}, 'NOM_DEPT1': {'type': 'String', 'width': 23, 'index': 3}}}, 'fields_correspondance': {'metadata_b': {'CODE_DEPT': 'CODE_DEPT1', 'NOM_DEPT': 'NOM_DEPT1'}}},
    },
    3: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_and_geometry,
        "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_b",
        "rename_geolayer_field": "auto",
        "return_value": {'metadata': {'name': 'merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY', 'fields': {'CODE_DEPT': {'type': 'String', 'width': 2, 'index': 0}, 'NOM_DEPT': {'type': 'String', 'width': 23, 'index': 1}, 'CODE_DEPT1': {'type': 'String', 'width': 2, 'index': 2}, 'NOM_DEPT1': {'type': 'String', 'width': 23, 'index': 3}}, 'geometry_ref': {'type': {'MultiPolygon', 'Polygon'}, 'crs': 2154}}, 'fields_correspondance': {'metadata_b': {'CODE_DEPT': 'CODE_DEPT1', 'NOM_DEPT': 'NOM_DEPT1'}}},
    },
    4: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_and_geometry,
        "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
        "field_name_filter_a": [],
        "field_name_filter_b": ['CODE_DEPT', 'NOM_DEPT'],
        "geometry_ref": "metadata_b",
        "rename_geolayer_field": "auto",
        "return_value": {
            "metadata": {
                "name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
                "fields": {
                    "CODE_DEPT": {"type": "String", "width": 2, "index": 0},
                    "NOM_DEPT": {"type": "String", "width": 23, "index": 1},
                },
                "geometry_ref": {"type": {"Polygon", "MultiPolygon"}, "crs": 2154},
            },
            "fields_correspondance": {},
        },
    },
    5: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_only,
        "geolayer_name": "FRANCE_DPT",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_b",
        "rename_geolayer_field": {"metadata_a": {'CODE_DEPT': "id_dept", 'NOM_DEPT': "name"}, "metadata_b": {'CODE_DEPT': 'CODE_DPT', 'NOM_DEPT': 'nom'}},
        "return_value": {'metadata': {'name': 'FRANCE_DPT', 'fields': {'id_dept': {'type': 'String', 'width': 2, 'index': 0}, 'name': {'type': 'String', 'width': 23, 'index': 1}, 'CODE_DPT': {'type': 'String', 'width': 2, 'index': 2}, 'nom': {'type': 'String', 'width': 23, 'index': 3}}}, 'fields_correspondance': {'metadata_a': {'CODE_DEPT': 'id_dept', 'NOM_DEPT': 'name'}, 'metadata_b': {'CODE_DEPT': 'CODE_DPT', 'NOM_DEPT': 'nom'}}}
    },
    6: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_only,
        "geolayer_name": "FRANCE_DPT",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_b",
        "rename_geolayer_field": {"metadata": {'CODE_DEPT': "id_dept", 'NOM_DEPT': "name"}, "metadata_b": {'CODE_DEPT': 'CODE_DPT', 'NOM_DEPT': 'nom'}},
        "return_value": variable_wrong_formatting.format(variable_name="rename_geolayer_field")
    },
    7: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_only,
        "geolayer_name": "FRANCE_DPT",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_b",
        "rename_geolayer_field": {"metadata_a": {'NOM_DEPT': "name"}, "metadata_b": {'NOM_DEPT': 'nom'}},
        "return_value": field_exists.format(field_name="CODE_DEPT")
    }
}


def test_all():

    # merge metadata
    print(test_function(merge_metadata, merge_metadata_parameters))


if __name__ == "__main__":
    test_all()
