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
    geolayer_fr_dept_geometry_only_force_rhr,
    geolayer_fr_dept_data_only,
    geolayer_fr_dept_data_and_geometry,
    geolayer_fr_dept_data_and_geometry_force_rhr,
    geolayer_fr_dept_data_and_geometry_extract,
    geolayer_fr_dept_data_and_geometry_extract_force_rhr
)

from geoformat.conf.error_messages import path_not_a_dir

# declare path
file_path_base = Path(__file__).parent.parent.parent.parent.joinpath
dir_test_path = create_test_dir(file_path_base=file_path_base, test_dir_path='tests/geoformat/driver/test/')

all_geometries_path = file_path_base(
    "tests/geoformat/driver/test/all_geometry_type_only.shp"
)

fr_dpt_generalize_path = file_path_base(
    "tests/geoformat/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_GEOMETRY_ONLY.shp"
)

geolayer_attributes_only_path = file_path_base(
    "tests/geoformat/driver/test/attributes_only.dbf"
)

geolayer_fr_dept_data_only_path = file_path_base(
    "tests/geoformat/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_ONLY.dbf"
)

geolayer_fr_dept_data_and_geometry_path_extract = file_path_base(
    "tests/geoformat/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY_EXTRACT.shp"
)

geolayer_fr_dept_data_and_geometry_path = file_path_base(
    "tests/geoformat/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_AND_GEOMETRY.shp"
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
        "geolayer": geolayer_fr_dept_data_and_geometry_extract,
        "path": geolayer_fr_dept_data_and_geometry_path_extract,
        "overwrite": True,
        "return_value": geolayer_fr_dept_data_and_geometry_path_extract,
    },
    3: {
        "geolayer": geolayer_fr_dept_geometry_only,
        "path": fr_dpt_generalize_path,
        "overwrite": True,
        "return_value": fr_dpt_generalize_path,
    },
    4: {
        "geolayer": geolayer_attributes_only_without_none_value,
        "path": geolayer_attributes_only_path,
        "overwrite": True,
        "return_value": geolayer_attributes_only_path,
    },
    5: {
        "geolayer": geolayer_fr_dept_data_only,
        "path": geolayer_fr_dept_data_only_path,
        "overwrite": True,
        "return_value": geolayer_fr_dept_data_only_path,
    },
    6: {
        "geolayer": geolayer_fr_dept_data_and_geometry,
        "path": geolayer_fr_dept_data_and_geometry_path,
        "overwrite": True,
        "return_value": geolayer_fr_dept_data_and_geometry_path,
    },
    7: {
        "geolayer": geolayer_fr_dept_population,
        "path": data_only_path,
        "overwrite": True,
        "return_value": data_only_path,
    },
}

shapefile_to_geolayer_parameters = {
    0: {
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
    1: {
        "path": file_path_base('tests/geoformat/driver/test/all_geometry_type_only_LineString.shp'),
        "field_name_filter": None,
        "rename_field_dict": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": True,
        "crs": None,
        "encoding": "utf8",
        "return_value": {'metadata': {'name': 'all_geometry_type_only_LineString', 'fields': {'id': {'type': 'Boolean', 'index': 0}}, 'geometry_ref': {'type': {'LineString', 'MultiLineString'}, 'extent': (-130.95, -34.25, 23.15, 77.95)}}, 'features': {0: {'attributes': {'id': False}, 'geometry': {'type': 'LineString', 'coordinates': [[8.919, 44.4074], [8.923, 44.4075]], 'bbox': (8.919, 44.4074, 8.923, 44.4075)}}, 1: {'attributes': {'id': True}, 'geometry': {'type': 'LineString', 'coordinates': [], 'bbox': []}}, 2: {'attributes': {'id': True}, 'geometry': {'type': 'MultiLineString', 'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]], 'bbox': (-130.95, -34.25, 23.15, 77.95)}}, 3: {'attributes': {'id': True}, 'geometry': {'type': 'LineString', 'coordinates': [], 'bbox': []}}, 4: {'attributes': {'id': True}, 'geometry': {'type': 'LineString', 'coordinates': [[8.919, 44.4074], [8.923, 44.4075]], 'bbox': (8.919, 44.4074, 8.923, 44.4075)}}, 5: {'attributes': {'id': True}, 'geometry': {'type': 'MultiLineString', 'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]], 'bbox': (-130.95, -34.25, 23.15, 77.95)}}, 6: {'attributes': {'id': True}, 'geometry': {'type': 'LineString', 'coordinates': [], 'bbox': []}}, 7: {'attributes': {'id': True}, 'geometry': {'type': 'LineString', 'coordinates': [[8.919, 44.4074], [8.923, 44.4075]], 'bbox': (8.919, 44.4074, 8.923, 44.4075)}}, 8: {'attributes': {'id': True}, 'geometry': {'type': 'MultiLineString', 'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]], 'bbox': (-130.95, -34.25, 23.15, 77.95)}}}},

    },
    2: {
        "path": file_path_base('tests/geoformat/driver/test/all_geometry_type_only_MultiPoint.shp'),
        "field_name_filter": None,
        "rename_field_dict": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": True,
        "crs": None,
        "encoding": "utf8",
        "return_value": {'metadata': {'name': 'all_geometry_type_only_MultiPoint', 'fields': {'id': {'type': 'Boolean', 'index': 0}}, 'geometry_ref': {'type': {'MultiPoint'}, 'extent': (-157.97, 19.61, -155.52, 21.46)}}, 'features': {0: {'attributes': {'id': False}, 'geometry': {'type': 'MultiPoint', 'coordinates': [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]], 'bbox': (-157.97, 19.61, -155.52, 21.46)}}, 1: {'attributes': {'id': True}, 'geometry': {'type': 'MultiPoint', 'coordinates': [], 'bbox': []}}, 2: {'attributes': {'id': True}, 'geometry': {'type': 'MultiPoint', 'coordinates': [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]], 'bbox': (-157.97, 19.61, -155.52, 21.46)}}, 3: {'attributes': {'id': True}, 'geometry': {'type': 'MultiPoint', 'coordinates': [], 'bbox': []}}, 4: {'attributes': {'id': True}, 'geometry': {'type': 'MultiPoint', 'coordinates': [], 'bbox': []}}}}
    },
    3: {
        "path": file_path_base('tests/geoformat/driver/test/all_geometry_type_only_Point.shp'),
        "field_name_filter": None,
        "rename_field_dict": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": True,
        "crs": None,
        "encoding": "utf8",
        "return_value": {'metadata': {'name': 'all_geometry_type_only_Point', 'fields': {'id': {'type': 'Boolean', 'index': 0}}, 'geometry_ref': {'type': {'Point'}, 'extent': (-115.81, 37.24, -115.81, 37.24)}}, 'features': {0: {'attributes': {'id': False}, 'geometry': {'type': 'Point', 'coordinates': [-115.81, 37.24], 'bbox': (-115.81, 37.24, -115.81, 37.24)}}, 1: {'attributes': {'id': True}, 'geometry': {'type': 'Point', 'coordinates': [], 'bbox': []}}, 2: {'attributes': {'id': True}, 'geometry': {'type': 'Point', 'coordinates': [-115.81, 37.24], 'bbox': (-115.81, 37.24, -115.81, 37.24)}}, 3: {'attributes': {'id': True}, 'geometry': {'type': 'Point', 'coordinates': [], 'bbox': []}}, 4: {'attributes': {'id': True}, 'geometry': {'type': 'Point', 'coordinates': [], 'bbox': []}}}}
    },
    4: {
        "path": file_path_base('tests/geoformat/driver/test/all_geometry_type_only_Polygon.shp'),
        "field_name_filter": None,
        "rename_field_dict": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": True,
        "crs": None,
        "encoding": "utf8",
        "return_value": {'metadata': {'name': 'all_geometry_type_only_Polygon', 'fields': {'id': {'type': 'Boolean', 'index': 0}}, 'geometry_ref': {'type': {'MultiPolygon', 'Polygon'}, 'extent': (-130.91, -34.29, 35.12, 77.91)}}, 'features': {0: {'attributes': {'id': False}, 'geometry': {'type': 'Polygon', 'coordinates': [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [-20.51, 1.51], [15.21, -10.81], [-5.21, 23.51]]], 'bbox': (-120.43, -20.28, 23.194, 57.322)}}, 1: {'attributes': {'id': True}, 'geometry': {'type': 'Polygon', 'coordinates': [], 'bbox': []}}, 2: {'attributes': {'id': True}, 'geometry': {'type': 'MultiPolygon', 'coordinates': [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]], 'bbox': (-130.91, -34.29, 35.12, 77.91)}}, 3: {'attributes': {'id': True}, 'geometry': {'type': 'Polygon', 'coordinates': [], 'bbox': []}}, 4: {'attributes': {'id': True}, 'geometry': {'type': 'Polygon', 'coordinates': [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [-20.51, 1.51], [15.21, -10.81], [-5.21, 23.51]]], 'bbox': (-120.43, -20.28, 23.194, 57.322)}}, 5: {'attributes': {'id': True}, 'geometry': {'type': 'MultiPolygon', 'coordinates': [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]], 'bbox': (-130.91, -34.29, 35.12, 77.91)}}, 6: {'attributes': {'id': True}, 'geometry': {'type': 'Polygon', 'coordinates': [], 'bbox': []}}, 7: {'attributes': {'id': True}, 'geometry': {'type': 'Polygon', 'coordinates': [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]], [[-5.21, 23.51], [-20.51, 1.51], [15.21, -10.81], [-5.21, 23.51]]], 'bbox': (-120.43, -20.28, 23.194, 57.322)}}, 8: {'attributes': {'id': True}, 'geometry': {'type': 'Polygon', 'coordinates': [], 'bbox': []}}}}
    },
    5: {
        "path": geolayer_fr_dept_data_and_geometry_path_extract,
        "field_name_filter": None,
        "rename_field_dict": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": False,
        "crs": None,
        "encoding": "utf8",
        "return_value": geolayer_fr_dept_data_and_geometry_extract_force_rhr
    },
    # 6: {
    #     "path": fr_dpt_generalize_path,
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
    #     "return_value": geolayer_fr_dept_geometry_only_force_rhr,
    # },
    7: {
        "path": geolayer_fr_dept_data_only_path,
        "field_name_filter": None,
        "rename_field_dict": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": True,
        "crs": None,
        "encoding": "utf8",
        "return_value": geolayer_fr_dept_data_only,
    },
    8: {
        "path": geolayer_fr_dept_data_and_geometry_path,
        "field_name_filter": None,
        "rename_field_dict": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": True,
        "crs": None,
        "encoding": "utf8",
        "return_value": geolayer_fr_dept_data_and_geometry_force_rhr,
    },
    9: {
        "path": data_only_path,
        "field_name_filter": None,
        "rename_field_dict": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "geometry_type_filter": None,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": False,
        "crs": None,
        "encoding": "utf8",
        "return_value": geolayer_fr_dept_population,
    },
}

def test_all():

    # geolayer_to_shapefile
    print(test_function(geolayer_to_shapefile, geolayer_to_shapefile_parameters))

    # shapefile to geolayer
    print(test_function(shapefile_to_geolayer, shapefile_to_geolayer_parameters))


    # delete_test_dir(dir_test_path=dir_test_path)

if __name__ == '__main__':
    test_all()


    # TODO add all raise Exception in test
    # TODO add docstring function everywhere
    # TODO when coordinates is EMPTY no bbox when bbox_extent is True


    # geolayer_to_shapefile(**{
    # "geolayer": geolayer_fr_dept_data_only,
    # "path": geolayer_fr_dept_data_only_path,
    # "overwrite": True,
    # })