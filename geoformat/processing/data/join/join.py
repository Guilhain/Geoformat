import copy
from geoformat.conf.error_messages import geolayer_attributes_missing, field_missing
from geoformat.index.attributes.hash import create_attribute_index
from geoformat.processing.data.join.merge_objects import merge_metadata, merge_feature
from geoformat.manipulation.feature_manipulation import rename_field_in_feature


def _check_input_geolayer_data(geolayer_a, geolayer_b, on_field_a, on_field_b):
    # check input data
    if "fields" in geolayer_a["metadata"]:
        if on_field_a not in geolayer_a["metadata"]["fields"]:
            raise Exception(field_missing.format(field_name=on_field_a))
    else:
        raise Exception(
            geolayer_attributes_missing.format(
                geolayer_name=geolayer_a["metadata"]["name"]
            )
        )

    if "fields" in geolayer_b["metadata"]:
        if on_field_a not in geolayer_b["metadata"]["fields"]:
            raise Exception(field_missing.format(field_name=on_field_b))
    else:
        raise Exception(
            geolayer_attributes_missing.format(
                geolayer_name=geolayer_b["metadata"]["name"]
            )
        )


def _join_create_output_geolayer(
    geolayer_a,
    geolayer_b,
    output_geolayer_name,
    field_name_filter_a,
    field_name_filter_b,
    geometry_ref,
    rename_output_geolayer_field,
):

    # merge geolayer metadata
    merge_metadata_result = merge_metadata(
        metadata_a=geolayer_a["metadata"],
        metadata_b=geolayer_b["metadata"],
        geolayer_name=output_geolayer_name,
        field_name_filter_a=field_name_filter_a,
        field_name_filter_b=field_name_filter_b,
        geometry_ref=geometry_ref,
        rename_geolayer_field=rename_output_geolayer_field,
    )
    output_metadata = merge_metadata_result["metadata"]
    rename_field_correspondance = merge_metadata_result["fields_correspondance"]

    # creating new geolayer
    output_geolayer = {"metadata": output_metadata, "features": {}}

    return output_geolayer, output_metadata, rename_field_correspondance


def _get_attributes_indexing_on_geolayer():

    pass


def _prepare_join(
    geolayer_a,
    geolayer_b,
    output_geolayer_name,
    on_field_a,
    on_field_b,
    field_name_filter_a,
    field_name_filter_b,
    rename_output_geolayer_field,
    geometry_ref,
):
    # check input geolayer
    _check_input_geolayer_data(
        geolayer_a=geolayer_a,
        geolayer_b=geolayer_b,
        on_field_a=on_field_a,
        on_field_b=on_field_b,
    )

    # create output geolayer, output_metadata and rename field correspondance
    (
        output_geolayer,
        output_metadata,
        rename_field_correspondance,
    ) = _join_create_output_geolayer(
        geolayer_a=geolayer_a,
        geolayer_b=geolayer_b,
        output_geolayer_name=output_geolayer_name,
        field_name_filter_a=field_name_filter_a,
        field_name_filter_b=field_name_filter_b,
        geometry_ref="metadata_a",
        rename_output_geolayer_field=rename_output_geolayer_field,
    )

    feature_geometry_ref = 'feature_{}'
    if geometry_ref == 'geolayer_a':
        feature_geometry_ref = feature_geometry_ref.format('a')
    elif geometry_ref == 'geolayer_b':
        feature_geometry_ref = feature_geometry_ref.format('b')
    else:
        raise Exception

    return output_geolayer, output_metadata, rename_field_correspondance, feature_geometry_ref


def _get_attributes_index(geolayer, field_name_to_index):

    # check if geolayer_join have an attributes index on on_field_join (if not we create it)
    if (
        field_index := geolayer["metadata"]
        .get("index", {})
        .get("attributes", {})
        .get(field_name_to_index)
                               is None
    ):
        field_index = create_attribute_index(
            geolayer=geolayer, field_name=field_name_to_index
        )

    return field_index


def join(
    geolayer_a,
    geolayer_b,
    on_field_a,
    on_field_b,
    output_geolayer_name,
    field_name_filter_a,
    field_name_filter_b,
    rename_output_geolayer_field="auto",
    geometry_ref="geolayer_a",
):
    output_geolayer, output_metadata, rename_field_correspondance, feature_geometry_ref = _prepare_join(
    geolayer_a,
    geolayer_b,
    output_geolayer_name,
    on_field_a,
    on_field_b,
    field_name_filter_a,
    field_name_filter_b,
    rename_output_geolayer_field,
    geometry_ref,
    )

    # create index
    on_field_a_index = _get_attributes_index(geolayer=geolayer_a, field_name_to_index=on_field_a)
    on_field_b_index = _get_attributes_index(geolayer=geolayer_b, field_name_to_index=on_field_b)

    # get common key value
    common_value_set = set(on_field_a_index['index'].keys()).intersection(set(on_field_b_index['index'].keys()))

    # get i_feat
    i_feat_list = []
    for common_value in common_value_set:
        for i_feat in on_field_a_index['index'][common_value]:
            i_feat_list.append(i_feat)

    output_geolayer_i_feat = 0
    for i_feat in sorted(i_feat_list):
        feature_a = geolayer_a['features'][i_feat]
        feature_a_field_value = feature_a.get('attributes').get(on_field_a)
        for i_feat_b in sorted(on_field_b_index['index'][feature_a_field_value]):
            feature_b = geolayer_b['features'][i_feat_b]
            new_feature = merge_feature(
                feature_a,
                feature_b,
                merge_metadata=output_metadata,
                field_name_filter_a=field_name_filter_a,
                field_name_filter_b=field_name_filter_b,
                rename_fields_a=rename_field_correspondance.get("metadata_a"),
                rename_fields_b=rename_field_correspondance.get("metadata_b"),
                geometry_ref=feature_geometry_ref
            )
            output_geolayer['features'][output_geolayer_i_feat] = new_feature
            output_geolayer_i_feat += 1

    return output_geolayer

def full_join(
    geolayer_a,
    geolayer_b,
    on_field_a,
    on_field_b,
    output_geolayer_name,
    field_name_filter_a,
    field_name_filter_b,
    rename_output_geolayer_field="auto",
    geometry_ref="geolayer_a",
):
    pass


def left_join(
    geolayer_left,
    geolayer_join,
    on_field_left,
    on_field_join,
    output_geolayer_name,
    field_name_filter_a=None,
    field_name_filter_b=None,
    rename_output_geolayer_field="auto",
):
    """ """
    # check input geolayer
    _check_input_geolayer_data(
        geolayer_a=geolayer_left,
        geolayer_b=geolayer_join,
        on_field_a=on_field_left,
        on_field_b=on_field_join,
    )

    # create output geolayer, output_metadata and rename field correspondance
    (
        output_geolayer,
        output_metadata,
        rename_field_correspondance,
    ) = _join_create_output_geolayer(
        geolayer_a=geolayer_left,
        geolayer_b=geolayer_join,
        output_geolayer_name=output_geolayer_name,
        field_name_filter_a=field_name_filter_a,
        field_name_filter_b=field_name_filter_b,
        geometry_ref="metadata_a",
        rename_output_geolayer_field=rename_output_geolayer_field,
    )

    # check if geolayer_join have an attributes index on on_field_join (if not we create it)
    on_field_join_index = _get_attributes_index(geolayer=geolayer_join, field_name_to_index=on_field_join)

    # loop on each features and make join
    output_geolayer_i_feat = 0
    for i_feat, feature_left in geolayer_left["features"].items():
        feature_join_list = []
        if feature_left_attributes := feature_left.get("attributes"):
            # get left field value
            if on_field_left_value := feature_left_attributes.get(on_field_left):
                # get join field value
                if on_field_join_i_feat_list := on_field_join_index["index"].get(
                    on_field_left_value
                ):
                    for geolayer_join_i_feat in on_field_join_i_feat_list:
                        feature_join_list.append(
                            geolayer_join["features"][geolayer_join_i_feat]
                        )
                # if not we create an empty feature
                else:
                    feature_join_list.append({})

        else:
            feature_join_list.append({})

        # merge feature_left with feature_join and add to output_geolayer
        for feature_join in feature_join_list:
            new_feature = merge_feature(
                feature_a=feature_left,
                feature_b=feature_join,
                merge_metadata=output_metadata,
                field_name_filter_a=field_name_filter_a,
                field_name_filter_b=field_name_filter_b,
                rename_fields_a=rename_field_correspondance.get("metadata_a"),
                rename_fields_b=rename_field_correspondance.get("metadata_b"),
                geometry_ref="feature_a",
            )

            output_geolayer["features"][output_geolayer_i_feat] = new_feature
            output_geolayer_i_feat += 1

    return output_geolayer


def right_join():

    pass
