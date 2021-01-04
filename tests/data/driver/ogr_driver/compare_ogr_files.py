from geoformat_lib.explore_data.print_data import print_features_data_table, print_metadata_field_table

def compare_geolayer(geolayer_a, geolayer_b):

    # compare this two version
    geolayer_a_metadata = print_metadata_field_table(geolayer_a)
    geolayer_b_metadata = print_metadata_field_table(geolayer_b)

    print('METADATA')

    metadata_list = [geolayer_a_metadata, geolayer_b_metadata]
    lines = [metadata_list[i].splitlines() for i in range(len(metadata_list))]
    for l in zip(*lines):
        print(*l, sep='\t')

    print('\n ATTRIBUTES')
    print(print_features_data_table(geolayer_a))
    print(print_features_data_table(geolayer_b))
