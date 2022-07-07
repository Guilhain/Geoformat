import copy
from geoformat.index.attributes.hash import create_attribute_index
from geoformat.processing.data.join.merge_metadata import merge_metadata

def left_join(geolayer_left, geolayer_join, on_field_left, on_field_join, rename_geolayer_field='auto'):

    # check if on_field_left and on_field_join exists
    if on_field_join_index := geolayer_join['metadata'].get('index', {}).get('attributes', {}).get(on_field_join) is None:
        on_field_join_index = create_attribute_index(geolayer=geolayer_join, field_name=on_field_join)

    # create output geolayer
    # merge geolayer metadata
    output_metadata, rename_field_correspondance = merge_metadata(
        metadata_a=geolayer_left['metadata'],
        metadata_b=geolayer_join['metadata'],
        geolayer_name=geolayer_left['metadata']['name'],
        field_name_filter_a=None,
        field_name_filter_b=None,
        geometry_ref='metadata_a',
        rename_geolayer_field=rename_geolayer_field
    )
    output_geolayer = {"metadata": output_metadata, "features": {}}

    # loop on each features and make join
    output_geolayer_i_feat = 0
    for i_feat, feature_left in geolayer_left['features'].items():
        # get left field value
        on_field_left_value = feature_left['attributes'][on_field_left]
        # rename left field value
        if field_left_rename_mapping := rename_field_correspondance.get('metadata_a'):
            for old_field_name, new_field_name in field_left_rename_mapping.items():
                on_field_left_value[new_field_name] = on_field_left_value[old_field_name]
                del on_field_left_value[old_field_name]

        # get join field value
        if on_field_join_i_feat_list := on_field_join_index['index'].get(on_field_left_value):
            for geolayer_join_i_feat in on_field_join_i_feat_list:
                feature_join_attributes = dict(geolayer_join['features'][geolayer_join_i_feat]['attributes'])
                # rename field if necessary
                for field_name, new_field_name in rename_field_correspondance['metadata_b'].items():
                    feature_join_attributes[new_field_name] = feature_join_attributes[field_name]
                    del feature_join_attributes[field_name]
                # print(feature, feature_join_attributes)
                new_feature = copy.deepcopy(feature_left)
                new_feature['attributes'].update(feature_join_attributes)
        else:
            new_feature = copy.deepcopy(feature_left)

        output_geolayer['features'][output_geolayer_i_feat] = new_feature
        output_geolayer_i_feat += 1

    return output_geolayer