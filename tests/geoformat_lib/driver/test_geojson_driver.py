from pathlib import Path

from geoformat_lib.driver.geojson_driver import (
    geojson_to_geolayer,
    geolayer_to_geojson
)

from tests.data.geolayers import (
    geolayer_fr_dept_population,
    geolayer_fr_dept_geometry_only
)


def test_geojson():

    # geolayer with data only
    data_only_path = Path(__file__).parent.parent.parent.parent.joinpath('tests/geoformat_lib/driver/test/dept_population.geojson')
    geolayer_to_geojson(
        geolayer=geolayer_fr_dept_population,
        path=data_only_path,
        overwrite=True,
        add_extension=True
    )
    geolayer_fr_dept_population_2 = geojson_to_geolayer(
        path=data_only_path,
        field_name_filter=None,
        geometry_type_filter=None,
        bbox_extent=True,
        bbox_filter=None,
        serialize=False,
        feature_limit=None,
        feature_offset=None,
        force_field_conversion=False,
        crs=None
    )

    # geolayer with geometry only
    geometry_only_path = Path(__file__).parent.parent.parent.parent.joinpath('tests/geoformat_lib/driver/test/FRANCE_DPT_GENERALIZE_LAMB93_ROUND_GEOMETRY_ONLY.geojson')
    geolayer_to_geojson(
        geolayer=geolayer_fr_dept_geometry_only,
        path=geometry_only_path,
        overwrite=True,
        add_extension=True
    )

    geolayer_fr_dept_geometry_only_2 = geojson_to_geolayer(
        path=geometry_only_path,
        field_name_filter=None,
        geometry_type_filter=None,
        bbox_extent=True,
        bbox_filter=None,
        serialize=False,
        feature_limit=None,
        feature_offset=None,
        force_field_conversion=False,
        crs=2154
    )

    from geoformat_lib.explore_data.print_data import print_features_data_table, print_metadata_field_table
    from tests.geoformat_lib.driver.ogr.compare_ogr_files import compare_geolayer

    compare_geolayer(geolayer_a=geolayer_fr_dept_geometry_only, geolayer_b=geolayer_fr_dept_geometry_only_2)


    return geolayer_fr_dept_population == geolayer_fr_dept_population_2 \
           and geolayer_fr_dept_geometry_only == geolayer_fr_dept_geometry_only_2


if __name__ == '__main__':
    print(test_geojson())


