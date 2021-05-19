from pathlib import Path

from geoformat_lib.driver.geojson_driver import (
    geojson_to_geolayer,
    geolayer_to_geojson
)

from tests.data.geolayers import (
    geolayer_geometry_only_all_geometries_type,
    geolayer_attributes_only_without_none_value,
    geolayer_fr_dept_population,
    geolayer_fr_dept_geometry_only,
    geolayer_fr_dept_data_only
)
from tests.test_all import test_function


# declare path
file_path_base = Path(__file__).parent.parent.parent.parent.joinpath
all_geometries_path = file_path_base('tests/geoformat_lib/driver/test/all_geometry_type_only.geojson')
geometry_only_path = file_path_base(
    'tests/geoformat_lib/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_GEOMETRY_ONLY.geojson')
geolayer_attributes_only_path = file_path_base('tests/geoformat_lib/driver/test/attributes_only.geojson')
geolayer_fr_dept_data_only_geojson_path = file_path_base(
    'tests/geoformat_lib/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_DATA_ONLY.geojson')
data_only_path = file_path_base('tests/geoformat_lib/driver/test/dept_population.geojson')

geolayer_to_geojson_parameters = {
    0: {
        "geolayer": geolayer_geometry_only_all_geometries_type,
        "path": all_geometries_path,
        "overwrite": True,
        "add_extension": True,
        "return_value": all_geometries_path
    },
    1: {
        "geolayer": geolayer_fr_dept_geometry_only,
        "path": geometry_only_path,
        "overwrite": True,
        "add_extension": True,
        "return_value": geometry_only_path
    },
    2: {
        "geolayer": geolayer_attributes_only_without_none_value,
        "path": geolayer_attributes_only_path,
        "overwrite": True,
        "add_extension": True,
        "return_value": geolayer_attributes_only_path
    },
    3: {
        "geolayer": geolayer_fr_dept_data_only,
        "path": geolayer_fr_dept_data_only_geojson_path,
        "overwrite": True,
        "add_extension": True,
        "return_value": geolayer_fr_dept_data_only_geojson_path
    },
    4: {
        "geolayer": geolayer_fr_dept_population,
        "path": data_only_path,
        "overwrite": True,
        "add_extension": True,
        "return_value": data_only_path
    }
}


geojson_to_geolayer_parameters = {
    0: {
        "path": all_geometries_path,
        "field_name_filter": None,
        "geometry_type_filter": None,
        "bbox_extent": False,
        "bbox_filter": None,
        "serialize": False,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": False,
        "crs": 4326,
        "return_value": geolayer_geometry_only_all_geometries_type
    },
    1: {
        "path": geometry_only_path,
        "field_name_filter": None,
        "geometry_type_filter": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": False,
        "crs": 2154,
        "return_value": geolayer_fr_dept_geometry_only
    },
    2: {
        "path": geolayer_attributes_only_path,
        "field_name_filter": None,
        "geometry_type_filter": None,
        "bbox_extent": False,
        "bbox_filter": None,
        "serialize": False,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": True,
        "crs": None,
        "return_value": geolayer_attributes_only_without_none_value
    },
    3: {
        "path": geolayer_fr_dept_data_only_geojson_path,
        "field_name_filter": None,
        "geometry_type_filter": None,
        "bbox_extent": True,
        "bbox_filter": None,
        "serialize": False,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": False,
        "crs": None,
        "return_value": geolayer_fr_dept_data_only
    },
    4: {
        "path": data_only_path,
        "field_name_filter": None,
        "geometry_type_filter": None,
        "bbox_extent": False,
        "bbox_filter": None,
        "serialize": False,
        "feature_limit": None,
        "feature_offset": None,
        "force_field_conversion": False,
        "crs": None,
        "return_value": geolayer_fr_dept_population
    }
}


def test_all():

    # geolayer_to_geojson
    print(test_function(geolayer_to_geojson, geolayer_to_geojson_parameters))

    # geojson_to_geolayer_parameters
    print(test_function(geojson_to_geolayer, geojson_to_geolayer_parameters))


if __name__ == '__main__':
    test_all()


