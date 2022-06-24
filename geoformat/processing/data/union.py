import copy

from geoformat.conf.error_messages import metadata_fields_not_same, metadata_geometry_crs
from geoformat.conversion.feature_conversion import feature_serialize, feature_deserialize

def union_metadata(metadata_a, metadata_b, metadata_name, feature_serialize=False):

    new_metadata = {"name": metadata_name}
    # check if field metadata are equal
    if metadata_a.get('fields') != metadata_b.get('fields'):
        raise Exception(metadata_fields_not_same)
    else:
        new_metadata['fields'] = copy.deepcopy(metadata_a['fields'])

    # if geometry
    metadata_a_geometry_ref = metadata_a.get('geometry_ref', {})
    metadata_b_geometry_ref = metadata_b.get('geometry_ref', {})
    if metadata_a_geometry_ref or metadata_b_geometry_ref:
        metadata_a_geometry_ref_type = copy.deepcopy(metadata_a_geometry_ref.get('type', set()))
        metadata_b_geometry_ref_type = copy.deepcopy(metadata_b_geometry_ref.get('type', set()))
        new_metadata_geometry_type = metadata_a_geometry_ref_type.union(metadata_b_geometry_ref_type)

        new_metadata['geometry_ref'] = {"type": new_metadata_geometry_type}
        metadata_a_geometry_ref_crs = metadata_a_geometry_ref.get('crs')
        metadata_b_geometry_ref_crs = metadata_b_geometry_ref.get('crs')
        if metadata_a_geometry_ref_crs or metadata_b_geometry_ref_crs:
            if metadata_a_geometry_ref_crs and metadata_b_geometry_ref_crs is None:
                crs = metadata_a_geometry_ref_crs
            elif metadata_b_geometry_ref_crs is None and metadata_b_geometry_ref_crs:
                crs = metadata_b_geometry_ref_crs
            else:
                if metadata_a_geometry_ref_crs != metadata_b_geometry_ref_crs:
                    raise Exception(metadata_geometry_crs)
                else:
                    crs = metadata_b_geometry_ref_crs
            new_metadata['geometry_ref']['crs'] = crs

    # if feature serialize
    if feature_serialize is True:
        new_metadata['feature_serialize'] = feature_serialize

    return new_metadata


def union_geolayer(geolayer_list, geolayer_name, serialize):
    """
    Union geolayers with compatible fields structure and non mixed coordinates reference system
    """
    for i_geolayer, geolayer in enumerate(geolayer_list):
        geolayer_metadata = geolayer['metadata']
        if i_geolayer == 0:
            previ_metadata = geolayer_metadata
        else:
            merge_metadata =union_metadata(metadata_a=previ_metadata, metadata_b=geolayer_metadata, metadata_name=geolayer_name, feature_serialize=serialize)
            previ_metadata = geolayer_metadata

    output_geolayer = {"metadata": merge_metadata, "features": {}}

    output_i_feat = 0
    for geolayer in geolayer_list:
        for i_feat, feature in geolayer['features'].items():
            # serialize data
            if serialize is True and geolayer['metadata'].get('feature_serialize', False) is False:
                feature = feature_serialize(feature=feature)
            elif serialize is False and geolayer['metadata'].get('feature_serialize', False) is True:
                feature = feature_deserialize(serialized_feature=feature)

            output_geolayer["features"][output_i_feat] = feature
            output_i_feat += 1

    return output_geolayer
