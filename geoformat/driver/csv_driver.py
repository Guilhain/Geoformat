import csv

import geoformat
from geoformat.conf.path import verify_input_path_is_file
from geoformat.conversion.feature_conversion import feature_list_to_geolayer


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
        raw_feature_list = list(csv.reader(csv_file, delimiter=delimiter))
        if header is True:
            field_name_list = raw_feature_list[0]
            raw_feature_list = raw_feature_list[1:]

        for i_row, row in enumerate(raw_feature_list):
            feature = {}
            feature['attributes'] = {field_name: row[i_field] for i_field, field_name in enumerate(field_name_list)}
            raw_feature_list[i_row] = feature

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
