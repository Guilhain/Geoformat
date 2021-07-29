import copy

import shapefile

from geoformat.conf.fields_variable import (
    geoformat_field_type_to_shapefile_field_type,
    recast_geoformat_field_type_to_shapefile_field_type,
    shapefile_format_value
)
from geoformat.conf.path import path_to_file_path
from geoformat.conversion.feature_conversion import features_fields_type_scan
from tests.data.geolayers import (
    geolayer_attributes_only,
)
from geoformat.conversion.fields_conversion import recast_field_value


def check_fields_metadata(geolayer, feature_recast=True, field_recast=True):
    # TODO code duplication with geojson driver
    # scan field metadata to check if field must have to be recast
    fields_metadata = geolayer['metadata'].get('fields', {})
    recast_field_mapping = {}
    recast_field_scan_list = []
    for field_name, field_metadata in fields_metadata.items():
        # check if field geoformat must be recast in output format
        recast_to_python_type = recast_geoformat_field_type_to_shapefile_field_type.get(field_metadata['type'], None)
        if recast_to_python_type:
            # TODO check with and precision min max
            recast_field_mapping[field_name] = {
                "recast_value_to_python_type": recast_to_python_type,
                "recast_value_to_output_type": 'C',  # TODO add conversion between python type and output type
                "recast_value_in_list": False,
                "resize_value_width": None,
                "resize_value_precision": None,
            }
        # if recasting is necessary
        if recast_to_python_type is not None:
            if field_recast is True:
                recast_field_scan_list.append(field_name)

    # TODO question : recast field can be different than str ?
    # scan all fields that will be recast to have information about (width and precision)
    if field_recast and recast_field_scan_list:
        field_scan = features_fields_type_scan(
            geolayer_or_feature_list=geolayer,
            field_name_filter=recast_field_scan_list,
            try_to_force_type=False)

        for field_name in recast_field_scan_list:
            field_name_scan_dict = field_scan[field_name]
            recast_field_name_dict = recast_field_mapping[field_name]
            recast_to_python_type = recast_field_name_dict['recast_value_to_python_type']
            if recast_to_python_type is str:
                # width
                field_name_scan_width = field_name_scan_dict['field_width_str']
                field_name_width = field_name_scan_width
                if field_name_width > 250:
                    field_name_width = 250
                recast_field_name_dict["resize_value_width"] = field_name_width



    return recast_field_mapping


def geoformat_feature_to_shapefile_feature(feature, shapefile_fields_metadata, recast_field_mapping, shapefile_format_value):

    output_feature = copy.deepcopy(feature)
    # attributes
    feature_attributes = output_feature.get('attributes', {})
    if feature_attributes:
        # recast field if necessary
        for field_name, field_name_recast in recast_field_mapping.items():
            feature_attributes[field_name] = recast_field_value(
                field_value=feature_attributes[field_name],
                recast_value_to_python_type=field_name_recast['recast_value_to_python_type'],
                recast_value_in_list=field_name_recast['recast_value_in_list'],
                resize_value_width=field_name_recast['resize_value_width'],
                resize_value_precision=field_name_recast['resize_value_precision'],
            )
        # reformat data
        for field_name, shp_field_metadata in shapefile_fields_metadata.items():
            if shp_field_metadata['fieldType'] in shapefile_format_value:
                reformat_function = shapefile_format_value[shp_field_metadata['fieldType']]
                feature_attributes[field_name] = reformat_function(
                    datetime_value=feature_attributes[field_name],
                    format=['year', 'month', 'day']
                )

    print(output_feature)
    # for field_name in feature_attributes:
    #     geoformat_field_type

    # geometry
    feature_geometry = feature.get('geometry', {})

    return output_feature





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
        geoformat_fields_metadata = geolayer['metadata'].get('fields', default_field)
        shapefile_fields_metadata = {}
        for field_name in geoformat_fields_metadata:
            geoformat_field_type = geoformat_fields_metadata[field_name]['type']
            shapefile_field_type = geoformat_field_type_to_shapefile_field_type.get(geoformat_field_type)
            shapefile_field_size = geoformat_fields_metadata[field_name].get('width', None)
            shapefile_field_decimal = geoformat_fields_metadata[field_name].get('precision', None)
            if field_name in recast_field_mapping:
                if recast_field_mapping[field_name]['recast_value_to_output_type']:
                    shapefile_field_type = recast_field_mapping[field_name]['recast_value_to_output_type']
                if recast_field_mapping[field_name]['resize_value_width']:
                    shapefile_field_size = recast_field_mapping[field_name]['resize_value_width']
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

            # save shapefile field metadata
            shapefile_fields_metadata[field_name] = shapefile_field_variable

        # create fields
        for field_name, shp_field_metadata in shapefile_fields_metadata.items():
            shp.field(**shp_field_metadata)


        # add feature
        # get geolayer fields metadata
        fields_metadata = geolayer['metadata'].get('fields', None)
        for i_feat, feature in geolayer['features'].items():

            shapefile_feature = geoformat_feature_to_shapefile_feature(
                feature=feature,
                shapefile_fields_metadata=shapefile_fields_metadata,
                recast_field_mapping=recast_field_mapping,
                shapefile_format_value=shapefile_format_value
            )
            if shapefile_feature.get('attributes'):
                feature_shapefile_values = [shapefile_feature['attributes'].get(field_name, None) for field_name in fields_metadata]
                print(feature_shapefile_values)
                print([type(value) for value in feature_shapefile_values])
                shp.record(*feature_shapefile_values)

            if shapefile_feature.get('geometry'):
                pass
            else:
                shp.null()

if __name__ == '__main__':

    dir_path = 'tests/geoformat/driver/test'
    geolayer_to_shapefile(geolayer=geolayer_attributes_only, path=dir_path)
