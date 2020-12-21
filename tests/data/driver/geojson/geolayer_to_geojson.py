from tests.data.geolayers import geolayer_attributes_only
from geoformat_lib.conversion.fields_conversion import recast_field
from geoformat_lib.explore_data.print_data import print_features_data_table, print_metadata_field_table
from geoformat_lib.driver.ogr.ogr_driver import geolayer_to_ogr_layer, ogr_layer_to_geolayer

# recast field_binary to string
geolayer_attributes_only = recast_field(
    geolayer_to_recast=geolayer_attributes_only,
    field_name_to_recast='field_binary',
    recast_to_geoformat_type='String',
    resize_width=255
)


path_geolayer_attirbutes_only = 'geolayer_attributes_only.geojson'
geolayer_to_ogr_layer(
    geolayer=geolayer_attributes_only,
    path=path_geolayer_attirbutes_only,
    driver_name='geojson'
)


# ogr_geolayer_attributes_only = ogr_layer_to_geolayer(path=path_geolayer_attirbutes_only)
#
# geolayer_to_ogr_layer(
#     geolayer=ogr_geolayer_attributes_only,
#     path='geolayer_attributes_only2.geojson',
#     driver_name='geojson'
# )
#

#
# print(print_metadata_field_table(ogr_geolayer_attributes_only))
# print(print_features_data_table(ogr_geolayer_attributes_only))