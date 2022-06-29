from geoformat.conf.format_data import value_to_iterable_value


def delete_feature(geolayer, i_feat_to_delete):
    """Delete given i_feat feature from geolayer

    TODO add an update for geometry_ref metadata
    """
    i_feat_to_delete_list = value_to_iterable_value(value=i_feat_to_delete, output_iterable_type=list)
    for i_feat in i_feat_to_delete_list:
        if i_feat in geolayer['features']:
            # TODO add delete (update) index (attributes and geometry) / matrix
            del geolayer['features'][i_feat]
        else:
            raise Exception()

    if not geolayer['features']:
        if 'fields' in geolayer['metadata']:
            del geolayer['metadata']['fields']

        if 'geometry_ref' in geolayer['metadata']:
            del geolayer['metadata']['geometry_ref']

        if 'index' in geolayer["metadata"]:
            del geolayer['metadata']['index']

        if 'matrix' in geolayer['metadata']['matrix']:
            del geolayer['metadata']['matrix']


    return geolayer
