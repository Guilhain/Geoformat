from geoformat.conf.fields_variable import (
    geoformat_field_type_to_shapefile_field_type,
    recast_geoformat_field_type_to_shapefile_field_type
)

from geoformat.conversion.feature_conversion import features_fields_type_scan

from geoformat.conf.path import path_to_file_path, verify_input_path_is_file

import shapefile

from tests.data.geolayers import (
    geolayer_attributes_only,
    geolayer_geometry_only_all_geometries_type,

)

def check_fields_metadata(geolayer, feature_recast=True, field_recast=True):
    # TODO code duplication with geojson driver
    # scan field metadata to check if field must have to be recast
    fields_metadata = geolayer['metadata'].get('fields', {})
    recast_field_mapping = {}
    recast_field_scan_list = []
    for field_name, field_metadata in fields_metadata.items():
        # check if field geoformat must be recast in output format
        recast_to_python_type = recast_geoformat_field_type_to_shapefile_field_type.get(field_metadata['type'], None)
        recast_field_mapping[field_name] = {
            "recast_value_to_python_type": recast_to_python_type,
            "recast_value_to_output_type": 'C',
            "resize_value_width": None,
            "resize_value_precision": None,
        }
        # if recasting is necessary
        if recast_to_python_type is not None:
            if field_recast is True:
                recast_field_scan_list.append(field_name)

    if recast_field_scan_list:
        field_scan = features_fields_type_scan(
            geolayer_or_feature_list=geolayer,
            field_name_filter=recast_field_scan_list,
            try_to_force_type=False)

    for field_name in recast_field_scan_list:
        recast_field_mapping[field_name][]
        if recast_to_python_type is str:
            recast_field_mapping[field_name]["resize_value_width"] = field_scan
            }
    print(recast_field_mapping.keys())

    return recast_field_mapping


def geoformat_feature_to_shapefile_feature(feature, recast_field_mapping):

    # attributes
    feature_attributes = feature.get('attributes', {})
    # recast field if necessary
    for field_name in recast_field_mapping:
        print(field_name)

    # geometry
    feature_geometry = feature.get('geometry', {})
    if feature_geometry:
        pass
    else:
        shp.null()





def geolayer_to_shapefile(geolayer, path, overwrite=False, add_extension=False):

    if add_extension:
        add_extension = '.shp'

    # check input path and deduce output path
    output_path = path_to_file_path(
        path=path,
        geolayer_name=geolayer['metadata']['name'],
        overwrite=overwrite,
        add_extension=add_extension
    )

    # encode output_path
    output_path = bytes(output_path).decode('utf8')

    # check fields metadata
    recast_field_mapping = check_fields_metadata(geolayer=geolayer)


    # create shapefile
    with shapefile.Writer(output_path) as shp:
        default_field = {"id": {"type": 'Integer'}}
        fields_metadata = geolayer['metadata'].get('fields', default_field)
        for field_name in fields_metadata:
            geoformat_field_type = fields_metadata[field_name]['type']
            shapefile_field_type = geoformat_field_type_to_shapefile_field_type.get(geoformat_field_type)
            shapefile_field_size = fields_metadata[field_name].get('width', None)
            shapefile_field_decimal = fields_metadata[field_name].get('precision', None)
            if field_name in recast_field_mapping:
                if recast_field_mapping[field_name]['recast_value_to_output_type']:
                    shapefile_field_type = recast_field_mapping[field_name]['recast_value_to_output_type']
                if recast_field_mapping[field_name]['resize_value_width']:
                    shapefile_field_size = recast_field_mapping[field_name]['shapefile_field_size']
                if recast_field_mapping[field_name]['resize_value_precision']:
                    shapefile_field_decimal = recast_field_mapping[field_name]['resize_value_precision']
            # TODO is it overkill ?
            shapefile_matching_field_variable_dict = {
                0: 'name',
                1: 'fieldType',
                2: 'size',
                3: 'decimal'
            }
            field_metadata_list = [field_name, shapefile_field_type, shapefile_field_size, shapefile_field_decimal]
            shapefile_field_variable = {}
            for i_metadata, field_metadata in enumerate(field_metadata_list):
                if field_metadata:
                    shapefile_field_variable[shapefile_matching_field_variable_dict[i_metadata]] = field_metadata

            # create field
            print(shapefile_field_variable)
            shp.field(**shapefile_field_variable)


        # add feature
        print(len(geolayer['features']))
        for i_feat, feature in geolayer['features'].items():

            shapefile_feature = geoformat_feature_to_shapefile_feature()


            feature_shapefile_values = [feature_attributes.get(field_name, None) for field_name in fields_metadata]
            shp.record(*feature_shapefile_values)






if __name__ == '__main__':
    dir_path = 'tests/geoformat/driver/test'
    geolayer_to_shapefile(geolayer=geolayer_attributes_only, path=dir_path)