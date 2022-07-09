import copy
from geoformat.conf.error_messages import geolayer_attributes_missing, field_missing
from geoformat.index.attributes.hash import create_attribute_index
from geoformat.processing.data.join.merge_metadata import merge_metadata
from geoformat.manipulation.feature_manipulation import rename_field_in_feature


def left_join(
    geolayer_left,
    geolayer_join,
    on_field_left,
    on_field_join,
    out_geolayer_name=None,
    field_name_filter_a=None,
    field_name_filter_b=None,
    rename_geolayer_field="auto",
):
    """

    """
    # check input data
    if "fields" in geolayer_left["metadata"]:
        if on_field_left not in geolayer_left["metadata"]["fields"]:
            raise Exception(field_missing.format(field_name=on_field_left))
    else:
        raise Exception(
            geolayer_attributes_missing.format(
                geolayer_name=geolayer_left["metadata"]["name"]
            )
        )

    if "fields" in geolayer_join["metadata"]:
        if on_field_left not in geolayer_join["metadata"]["fields"]:
            raise Exception(field_missing.format(field_name=on_field_join))
    else:
        raise Exception(
            geolayer_attributes_missing.format(
                geolayer_name=geolayer_join["metadata"]["name"]
            )
        )

    # check if geolayer_join have an attributes index on on_field_join (if not we create it)
    if on_field_join_index := geolayer_join['metadata'].get('index', {}).get('attributes', {}).get(on_field_join) is None:
        on_field_join_index = create_attribute_index(geolayer=geolayer_join, field_name=on_field_join)

    # create output geolayer
    # merge geolayer metadata
    merge_metadata_result = merge_metadata(
        metadata_a=geolayer_left["metadata"],
        metadata_b=geolayer_join["metadata"],
        geolayer_name=out_geolayer_name or geolayer_left["metadata"]["name"],
        field_name_filter_a=field_name_filter_a,
        field_name_filter_b=field_name_filter_b,
        geometry_ref="metadata_a",
        rename_geolayer_field=rename_geolayer_field,
    )
    output_metadata = merge_metadata_result["metadata"]
    rename_field_correspondance = merge_metadata_result["fields_correspondance"]

    # creating new geolayer
    output_geolayer = {"metadata": output_metadata, "features": {}}

    # loop on each features and make join
    output_geolayer_i_feat = 0
    for i_feat, feature_left in geolayer_left["features"].items():
        if feature_left_attributes := feature_left.get('attributes'):
            # get left field value
            if on_field_left_value := feature_left_attributes.get(on_field_left):
                # rename left field value
                if field_left_rename_mapping := rename_field_correspondance.get('metadata_a'):
                    for old_field_name, new_field_name in field_left_rename_mapping.items():
                        feature_left = rename_field_in_feature(feature=feature_left, old_field_name=old_field_name, new_field_name=new_field_name)

        # get join field value
        if on_field_join_i_feat_list := on_field_join_index['index'].get(on_field_left_value):
            for geolayer_join_i_feat in on_field_join_i_feat_list:
                feature_join_feature = dict(geolayer_join['features'][geolayer_join_i_feat])
                # rename field if necessary
                for old_field_name, new_field_name in rename_field_correspondance['metadata_b'].items():
                    feature_join_feature = rename_field_in_feature(feature=feature_join_feature, old_field_name=old_field_name, new_field_name=new_field_name)
                new_feature = copy.deepcopy(feature_left)
                new_feature['attributes'].update(feature_join_feature['attributes'])
        else:
            new_feature = copy.deepcopy(feature_left)

        output_geolayer["features"][output_geolayer_i_feat] = new_feature
        output_geolayer_i_feat += 1

    return output_geolayer
