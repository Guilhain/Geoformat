import csv

from geoformat.conf.path import path_to_file_path, verify_input_path_is_file
from geoformat.conversion.feature_conversion import feature_list_to_geolayer, feature_deserialize
from geoformat.conversion.fields_conversion import recast_field_value
from geoformat.driver.common_driver import get_recast_field_type_mapping
from geoformat.conf.fields_variable import geoformat_field_type_to_csv_field_type


def _from_csv_get_features_list(csv_reader, header):
    """
    Take csv reader object and yield csv row into geoformat feature

    :param csv_reader: csv reader object.
    :param header: Specifies that the file contains a header line with the names of each column in the file. (bool)

    :return: geoformat Feature
    """
    for i_row, row in enumerate(csv_reader):
        if i_row == 0:
            if header is True:
                field_name_list = list(row)
                continue
            else:
                field_name_list = ['field_{}'.format(i_field) for i_field in range(len(row))]

        feature = {}
        feature['attributes'] = {field_name: row[i_field] for i_field, field_name in enumerate(field_name_list)}
        yield feature


def csv_to_geolayer(
        path,
        delimiter=',',
        header=True,
        field_name_filter=None,
        force_field_conversion=False,
        serialize=False,
):
    """
    From csv file get a geolayer.

    :param path: path to csv file
    :param delimiter: Specifies the character that separates columns within each row (line) of the file.
     The default is comma character.
    :param header: Specifies that the file contains a header line with the names of each column in the file. (bool)
    :param field_name_filter: filter only on specified field_name (can be a list)
    :param force_field_conversion: True if you want to force value in field (can change field type) / False if you want
           to deduce field type without forcing field type.
    :param serialize: True if features in geolayer are serialized (can reduce performance) / False if not.

    :return: geolayer
    """
    # verify that path exist
    p = verify_input_path_is_file(path)

    with open(p, 'r') as csv_file:
        raw_feature_list = csv.reader(csv_file, delimiter=delimiter)

        raw_feature_list = list(_from_csv_get_features_list(csv_reader=raw_feature_list, header=header))

        geolayer = feature_list_to_geolayer(
            feature_list=raw_feature_list,
            geolayer_name=p.stem,
            field_name_filter=field_name_filter,
            force_field_conversion=force_field_conversion,
            crs=None,
            serialize=serialize
        )

        return geolayer




def geoformat_feature_to_csv_feature(feature, recast_field_mapping, string_field_name, null_string, quote_character):
    """
    Make transformation between geoformat feature to geojson feature.

    :param feature: geoformat feature
    :param recast_field_mapping:
    :return: dict like geoformat feature but with attributes and geometry in csv format
    """
    # get geometries
    geometry = dict(feature.get('geometry', {}))
    # delete bbox if exists
    geometry.pop('bbox', None)
    # get attributes and clean it
    attributes = dict(feature.get('attributes', {}))
    attributes = feature_attributes_to_csv_attributes(attributes, recast_field_mapping)

    for field_name, value in attributes.items():
        if field_name in string_field_name:
            attributes[field_name] = '{}{}{}'.format(quote_character, value, quote_character)
        if value is None:
            attributes[field_name] = null_string


    return {'attributes': attributes, 'geometry': geometry}


def feature_attributes_to_csv_attributes(attributes, recast_field_mapping=None):
    """
    Transforms feature's attributes to geojson properties

    :param attributes: feature attributes
    :param recast_field_mapping: config dict to recast field to geojson properties format
    :return: formatted geojson properties
    """
    if attributes:
        # check is data are serialized or not
        csv_attributes = dict(attributes)

        # if recast_field_mapping
        if recast_field_mapping is not None:
            for field_name, field_name_mapping in recast_field_mapping.items():
                field_value_to_recast = attributes.get(field_name, None)
                if field_value_to_recast:
                    field_value_recast = recast_field_value(field_value=field_value_to_recast, **field_name_mapping)
                    csv_attributes[field_name] = field_value_recast
    else:
        csv_attributes = {}

    return csv_attributes


def geolayer_to_csv(
        geolayer,
        path,
        overwrite=False,
        add_extension=False,
        delimiter=',',
        header=True,
        null_string='',
        quote_character='"',
        write_geometry=None
):
    """
        Save geolayer to geojson format

    """
    # check input path and deduce output path
    output_path = path_to_file_path(
        path=path,
        geolayer_name=geolayer['metadata']['name'],
        overwrite=overwrite,
        add_extension=add_extension
    )

    with open(output_path, 'w') as csv_file:


        string_field_name = [field_name for field_name in geolayer['metadata']['fields'] if geolayer['metadata']['fields'][field_name]['type'] == 'String']
        print(string_field_name)

        header_line = []
        if header is True:
            header_line = delimiter.join(geolayer['metadata']['fields'].keys())
            print(header_line)

        # scan field metadata to check if field must have to be recast
        fields_metadata = geolayer['metadata'].get('fields', {})
        recast_field_mapping = get_recast_field_type_mapping(
            fields_metadata=fields_metadata,
            geformat_type_to_output_driver_type=geoformat_field_type_to_csv_field_type
        )
        print(recast_field_mapping)
        features_lines = [None] * len(geolayer['features'])
        for i_line, (i_feat, feature) in enumerate(geolayer['features'].items()):
            csv_feature = geoformat_feature_to_csv_feature(
                feature=feature,
                recast_field_mapping=recast_field_mapping,
                string_field_name=string_field_name,
                null_string=null_string,
                quote_character=quote_character
            )
            # format attributes
            csv_attributes = csv_feature.get('attributes', [])
            print(csv_attributes)
            csv_feature_line = delimiter.join([value for field_name, value in csv_attributes.items()])

            # add geometry
            csv_feature_line += csv_attributes.get('geometry', '')

            features_lines[i_line] = csv_feature_line

        # format and write
        csv_lines = [header_line] + features_lines
        csv_txt = "\n".join(csv_lines)
        csv_file.write(csv_txt)



if __name__ == '__main__':
    from tests.data.geolayers import geolayer_fr_dept_population, geolayer_attributes_only_without_none_value

    geolayer = geolayer_attributes_only_without_none_value
    geolayer_to_csv(geolayer=geolayer, path='test_csv_export.csv', overwrite=True)

