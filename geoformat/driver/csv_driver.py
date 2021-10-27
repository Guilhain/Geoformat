import csv

import geoformat
from geoformat.conf.path import verify_input_path_is_file
from geoformat.conversion.feature_conversion import feature_list_to_geolayer


def from_csv_get_features_list(csv_reader, header):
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

    # verify that path exist
    p = verify_input_path_is_file(path)

    with open(p, 'r') as csv_file:
        raw_feature_list = csv.reader(csv_file, delimiter=delimiter)

        raw_feature_list = list(from_csv_get_features_list(csv_reader=raw_feature_list, header=header))

        geolayer = feature_list_to_geolayer(
            feature_list=raw_feature_list,
            geolayer_name=p.stem,
            field_name_filter=field_name_filter,
            force_field_conversion=force_field_conversion,
            crs=None,
            serialize=serialize
        )

        return geolayer



if __name__ == '__main__':
    p = 'BTC_DAILY_PRICE.csv'
    geolayer = csv_to_geolayer(path=p, force_field_conversion=True)

    print(geoformat.print_metadata_field_table(geolayer))
    print(geoformat.print_features_data_table(geolayer))

    # p = 'BTC_DAILY_PRICE_no_header.csv'
    # geolayer = csv_to_geolayer(path=p, force_field_conversion=True, header=False)
    #
    # print(geoformat.print_metadata_field_table(geolayer))
    # # print(geoformat.print_features_data_table(geolayer))
