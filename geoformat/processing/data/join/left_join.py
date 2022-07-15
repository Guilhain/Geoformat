import copy
from geoformat.conf.error_messages import geolayer_attributes_missing, field_missing
from geoformat.index.attributes.hash import create_attribute_index
from geoformat.processing.data.join.merge_objects import (
    merge_metadata,
    merge_feature
)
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
                # get join field value
                if on_field_join_i_feat_list := on_field_join_index['index'].get(on_field_left_value):
                    for geolayer_join_i_feat in on_field_join_i_feat_list:
                        feature_join = geolayer_join['features'][geolayer_join_i_feat]
                        new_feature = merge_feature(
                            feature_a=feature_left,
                            feature_b=feature_join,
                            merge_metadata=output_metadata,
                            field_name_filter_a=field_name_filter_a,
                            field_name_filter_b=field_name_filter_b,
                            rename_fields_a=rename_field_correspondance.get('metadata_a'),
                            rename_fields_b=rename_field_correspondance.get('metadata_b'),
                            geometry_ref='feature_a'
                        )
        else:
            new_feature = copy.deepcopy(feature_left)

        output_geolayer["features"][output_geolayer_i_feat] = new_feature
        output_geolayer_i_feat += 1

    return output_geolayer
