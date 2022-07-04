import copy
from geoformat.manipulation.metadata_manipulation import drop_field_that_not_exists_in_metadata


def merge_metadata(
    metadata_a,
    metadata_b,
    geolayer_name,
    field_name_filter_a=None,
    field_name_filter_b=None,
    geometry_ref='metadata_a',
    rename_geolayer_field='auto',
):
    """
    When a join is performed between two geolayers : it results a new geolayer whose attribute component is the result
    of the merging of fields metadata.
    You can optionally choose here to keep the geometry metadata of this or that geolayer.

    In output we receive not only a new metadata but also a fields correspondance table : in case fields with the same
    name exist between the two geolayers a mapping table is provided as output.

    """
    metadata_merged = copy.deepcopy(metadata_a)
    metadata_b = copy.deepcopy(metadata_b)
    metadata_merged["name"] = geolayer_name
    geolayer_b_name = metadata_b['name']

    # clean index and matrix
    if 'index' in metadata_merged:
        del metadata_merged['index']
    if 'matrix' in metadata_merged:
        del metadata_merged['matrix']

    if field_name_filter_a and metadata_merged.get('fields'):
        drop_field_that_not_exists_in_metadata(metadata=metadata_merged, not_deleting_field_name_or_field_name_list=field_name_filter_a)
    if field_name_filter_b and metadata_b.get('fields'):
        drop_field_that_not_exists_in_metadata(metadata=metadata_b, not_deleting_field_name_or_field_name_list=field_name_filter_b)

    rename_field_correspondance = {}
    for key, value in metadata_b.items():
        if key == 'fields':
            for geolayer_b_field_name, geolayer_b_field_metadata in metadata_b[key].items():
                if metadata_merged['fields'].get(geolayer_b_field_name):
                    if geolayer_b_name not in rename_field_correspondance:
                        rename_field_correspondance[geolayer_b_name] = {}
                    if rename_geolayer_field == 'auto':
                        exists = True
                        it = 1
                        new_field_name = geolayer_b_field_name
                        while exists is True:
                            new_field_name = f'{new_field_name}{it}'
                            if new_field_name in metadata_merged['fields']:
                                it += 1
                            else:
                                exists = False
                    else:
                        new_field_name = rename_geolayer_field[metadata_b['name']].get(geolayer_b_field_name)
                        if new_field_name is None:
                            raise Exception(f'{geolayer_b_field_name} still exists in geolayer')
                    rename_field_correspondance[geolayer_b_name][geolayer_b_field_name] = new_field_name
                else:
                    new_field_name = geolayer_b_field_name

                metadata_merged['fields'][new_field_name] = dict(geolayer_b_field_metadata)
                # reorder index
                metadata_merged['fields'][new_field_name]['index'] = len(metadata_merged['fields']) - 1

        if key == 'geometry_ref':
            if geometry_ref == 'geolayer_b':
                metadata_merged['geometry_ref'] = copy.deepcopy(metadata_b['geometryr_ref'])

    return {'metadata': metadata_merged, 'fields_correspondance': rename_field_correspondance}