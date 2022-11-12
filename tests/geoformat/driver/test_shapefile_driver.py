from geoformat.driver.esri_shapefile_driver import (
    geolayer_to_shapefile,
    shapefile_to_geolayer
)
from tests.utils.tests_utils import (
    test_function,
    create_test_dir,
    delete_test_dir
)
from pathlib import Path

from tests.data.geolayers import (
    geolayer_geometry_only_all_geometries_type,
    geolayer_attributes_only_without_none_value,
    geolayer_fr_dept_population,
    geolayer_fr_dept_geometry_only,
    geolayer_fr_dept_data_only,
    geolayer_fr_dept_data_and_geometry,
)

from geoformat.conf.error_messages import path_not_a_dir

# declare path
file_path_base = Path(__file__).parent.parent.parent.parent.joinpath
dir_test_path = create_test_dir(file_path_base=file_path_base, test_dir_path='tests/geoformat/driver/test/')

all_geometries_path = file_path_base(
    "tests/geoformat/driver/test/all_geometry_type_only.shp"
)

fr_dpt_generalize = file_path_base(
    "tests/geoformat/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_GEOMETRY_ONLY.shp"
)

geolayer_attributes_only_path = file_path_base(
    "tests/geoformat/driver/test/attributes_only.dbf"
)

geolayer_fr_dept_data_only_path = file_path_base(
    "tests/geoformat/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_ONLY.dbf"
)

geolayer_fr_dept_data_and_geometry_path = file_path_base(
    "tests/geoformat/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND.shp"
)
data_only_path = file_path_base(
    "tests/geoformat/driver/test/dept_population.dbf"
)

geolayer_to_shapefile_parameters = {
    0: {
        "geolayer": geolayer_geometry_only_all_geometries_type,
        "path": dir_test_path,
        "overwrite": True,
        "return_value": (
            file_path_base('tests/geoformat/driver/test/all_geometry_type_only_LineString.shp'),
            file_path_base('tests/geoformat/driver/test/all_geometry_type_only_MultiPoint.shp'),
            file_path_base('tests/geoformat/driver/test/all_geometry_type_only_Point.shp'),
            file_path_base('tests/geoformat/driver/test/all_geometry_type_only_Polygon.shp'),

        ),
    },
    1: {
        "geolayer": geolayer_geometry_only_all_geometries_type,
        "path": all_geometries_path,
        "overwrite": True,
        "return_value": path_not_a_dir.format(path=all_geometries_path),
    },
    2: {
        "geolayer": geolayer_fr_dept_geometry_only,
        "path": fr_dpt_generalize,
        "overwrite": True,
        "return_value": fr_dpt_generalize,
    },
    3: {
        "geolayer": geolayer_attributes_only_without_none_value,
        "path": geolayer_attributes_only_path,
        "overwrite": True,
        "return_value": geolayer_attributes_only_path,
    },
    4: {
        "geolayer": geolayer_fr_dept_data_only,
        "path": geolayer_fr_dept_data_only_path,
        "overwrite": True,
        "return_value": geolayer_fr_dept_data_only_path,
    },
    5: {
        "geolayer": geolayer_fr_dept_data_and_geometry,
        "path": geolayer_fr_dept_data_and_geometry_path,
        "overwrite": True,
        "return_value": geolayer_fr_dept_data_and_geometry_path,
    },
    6: {
        "geolayer": geolayer_fr_dept_population,
        "path": data_only_path,
        "overwrite": True,
        "return_value": data_only_path,
    },
}

shapefile_to_geolayer_parameters = {
    1: {
        "path": geolayer_attributes_only_path,
        "field_name_filter": None,
        "rename_field_dict": {
            'field_inte': 'field_integer',
            "field_int1": "field_integer_list",
            "field_rea1": "field_real_list",
            "field_stri": "field_string",
            "field_str1": "field_string_list",
            "field_dat1": "field_datetime",
            "field_bina": "field_binary",
            "field_bool": "field_boolean"
        },
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": True,
        "crs": None,
        "encoding": "utf8",
        "return_value": geolayer_attributes_only_without_none_value,
    },
    # 0: {
    #     "geolayer": geolayer_geometry_only_all_geometries_type,
    #     "path": dir_test_path,
    #     "overwrite": True,
    #     "return_value": (
    #         file_path_base('tests/geoformat/driver/test/all_geometry_type_only_LineString.shp'),
    #         file_path_base('tests/geoformat/driver/test/all_geometry_type_only_MultiPoint.shp'),
    #         file_path_base('tests/geoformat/driver/test/all_geometry_type_only_Point.shp'),
    #         file_path_base('tests/geoformat/driver/test/all_geometry_type_only_Polygon.shp'),
    #
    #     ),
    # },
    # 2: {
    #     "path": fr_dpt_generalize,
    #     "field_name_filter": None,
    #     "rename_field_dict": None,
    #     "bbox_extent": True,
    #     "bbox_filter": None,
    #     "serialize": False,
    #     "geometry_type_filter": None,
    #     "feature_limit": None,
    #     "feature_offset": None,
    #     "force_field_conversion": True,
    #     "crs": None,
    #     "encoding": "utf8",
    #     "return_value": geolayer_fr_dept_geometry_only,
    # },
    # 4: {
    #     "path": geolayer_fr_dept_data_only_path,
    #     "field_name_filter": None,
    #     "rename_field_dict": None,
    #     "bbox_extent": True,
    #     "bbox_filter": None,
    #     "serialize": False,
    #     "geometry_type_filter": None,
    #     "feature_limit": None,
    #     "feature_offset": None,
    #     "force_field_conversion": True,
    #     "crs": None,
    #     "encoding": "utf8",
    #     "return_value": geolayer_fr_dept_data_only,
    # },
    # 5: {
    #     "path": geolayer_fr_dept_data_and_geometry_path,
    #     "field_name_filter": None,
    #     "rename_field_dict": None,
    #     "bbox_extent": True,
    #     "bbox_filter": None,
    #     "serialize": False,
    #     "geometry_type_filter": None,
    #     "feature_limit": None,
    #     "feature_offset": None,
    #     "force_field_conversion": True,
    #     "crs": None,
    #     "encoding": "utf8",
    #     "return_value": geolayer_fr_dept_data_and_geometry,
    # },
    # 6: {
    #     "path": data_only_path,
    #     "field_name_filter": None,
    #     "rename_field_dict": None,
    #     "bbox_extent": True,
    #     "bbox_filter": None,
    #     "serialize": False,
    #     "geometry_type_filter": None,
    #     "feature_limit": None,
    #     "feature_offset": None,
    #     "force_field_conversion": True,
    #     "crs": None,
    #     "encoding": "utf8",
    #     "return_value": geolayer_fr_dept_population,
    # },
}

def test_all():

    # geolayer_to_shapefile
    print(test_function(geolayer_to_shapefile, geolayer_to_shapefile_parameters))

    # shapefile to geolayer
    print(test_function(shapefile_to_geolayer, shapefile_to_geolayer_parameters))


    # delete_test_dir(dir_test_path=dir_test_path)

if __name__ == '__main__':
    test_all()

    # TODO fix error on :
    #   - field_real
    #   - field_real_list
    #   - field_string_list
    # TODO add all raise Exception in test
    
    # geolayer_to_shapefile(**{
    # "geolayer": geolayer_fr_dept_data_only,
    # "path": geolayer_fr_dept_data_only_path,
    # "overwrite": True,
    # })