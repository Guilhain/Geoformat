from pathlib import Path

from geoformat_lib.driver.geojson_driver import (
    geojson_to_geolayer,
    geolayer_to_geojson
)

from tests.data.geolayers import geolayer_fr_dept_population


def test_geojson():
    test_path = Path(__file__).parent.parent.parent.parent.joinpath('tests/geoformat_lib/driver/test/dept_population.geojson')
    geolayer_to_geojson(
        geolayer=geolayer_fr_dept_population,
        path=test_path,
        overwrite=True,
        add_extension=True
    )
    geolayer_fr_dept_population_2 = geojson_to_geolayer(
        path=test_path,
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

    return geolayer_fr_dept_population == geolayer_fr_dept_population_2


if __name__ == '__main__':
    test_geojson()


