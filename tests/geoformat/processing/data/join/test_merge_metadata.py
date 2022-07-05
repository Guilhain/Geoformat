from test_all import test_function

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
        "return_value": {
            "metadata": {
                "name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
                "fields": {
                    "CODE_DEPT": {"type": "String", "width": 2, "index": 0},
                    "NOM_DEPT": {"type": "String", "width": 23, "index": 1},
                    "CODE_DEPT1": {"type": "String", "width": 2, "index": 2},
                    "NOM_DEPT1": {"type": "String", "width": 23, "index": 3},
                },
                "geometry_ref": {"type": {"Polygon", "MultiPolygon"}, "crs": 2154},
            },
            "fields_correspondance": {
                "CODE_DEPT": "CODE_DEPT1",
                "NOM_DEPT": "NOM_DEPT1",
            },
        },
    },
    1: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_and_geometry,
        "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_a",
        "rename_geolayer_field": "auto",
        "return_value": {
            "metadata": {
                "name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
                "fields": {
                    "CODE_DEPT": {"type": "String", "width": 2, "index": 0},
                    "NOM_DEPT": {"type": "String", "width": 23, "index": 1},
                    "CODE_DEPT1": {"type": "String", "width": 2, "index": 2},
                    "NOM_DEPT1": {"type": "String", "width": 23, "index": 3},
                },
            },
            "fields_correspondance": {
                "CODE_DEPT": "CODE_DEPT1",
                "NOM_DEPT": "NOM_DEPT1",
            },
        },
    },
    2: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_and_geometry,
        "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_a",
        "rename_geolayer_field": "auto",
        "return_value": {
            "metadata": {
                "name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
                "fields": {
                    "CODE_DEPT": {"type": "String", "width": 2, "index": 0},
                    "NOM_DEPT": {"type": "String", "width": 23, "index": 1},
                    "CODE_DEPT1": {"type": "String", "width": 2, "index": 2},
                    "NOM_DEPT1": {"type": "String", "width": 23, "index": 3},
                },
            },
            "fields_correspondance": {
                "CODE_DEPT": "CODE_DEPT1",
                "NOM_DEPT": "NOM_DEPT1",
            },
        },
    },
    3: {
        "metadata_a": metadata_fr_dept_data_only,
        "metadata_b": metadata_fr_dept_data_and_geometry,
        "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
        "field_name_filter_a": None,
        "field_name_filter_b": None,
        "geometry_ref": "metadata_b",
        "rename_geolayer_field": "auto",
        "return_value": {
            "metadata": {
                "name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
                "fields": {
                    "CODE_DEPT": {"type": "String", "width": 2, "index": 0},
                    "NOM_DEPT": {"type": "String", "width": 23, "index": 1},
                    "CODE_DEPT1": {"type": "String", "width": 2, "index": 2},
                    "NOM_DEPT1": {"type": "String", "width": 23, "index": 3},
                },
                "geometry_ref": {"type": {"Polygon", "MultiPolygon"}, "crs": 2154},
            },
            "fields_correspondance": {
                "CODE_DEPT": "CODE_DEPT1",
                "NOM_DEPT": "NOM_DEPT1",
            },
        },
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
}


def test_all():

    # merge metadata
    print(test_function(merge_metadata, merge_metadata_parameters))


if __name__ == "__main__":
    # print(merge_metadata(**{"metadata_a": metadata_fr_dept_data_only,
    #     "metadata_b": metadata_fr_dept_data_and_geometry,
    #     "geolayer_name": "merge_FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY",
    #     "field_name_filter_a": None,
    #     "field_name_filter_b": None,
    #     "geometry_ref": "metadata_a",
    #     "rename_geolayer_field": "auto"}))
    test_all()
