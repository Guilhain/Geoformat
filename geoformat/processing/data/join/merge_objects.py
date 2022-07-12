import copy
from geoformat.manipulation.metadata_manipulation import (
    drop_field_that_not_exists_in_metadata,
    rename_field_in_metadata
)
from geoformat.conf.format_data import (
    value_to_iterable_value
)

from geoformat.conf.error_messages import (
    variable_wrong_formatting,
    field_exists
)


def _merge_metadata_rename_field(metadata, metadata_name, field_to_rename_dict,  rename_field_correspondance):
    """
    function build for merge_metadata
    """
    for i_field, (old_field_name, new_field_name) in enumerate(field_to_rename_dict.items()):
        metadata = rename_field_in_metadata(
            metadata=metadata,
            old_field_name=old_field_name,
            new_field_name=new_field_name
        )
        if i_field == 0:
            rename_field_correspondance[metadata_name] = {}
        rename_field_correspondance[metadata_name][old_field_name] = new_field_name

    return metadata, rename_field_correspondance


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

    :param metadata_a: first metadata to merge
    :param metadata_b: second metadata to merge
    :param geolayer_name: new name of geolayer
    :param field_name_filter_a: field name filter for metadata_a
    :param field_name_filter_b: field name filter for metadata_b
    :param geometry_ref: name the metadata that keep the geometry_ref metadata (default : metadata_a)
    :param rename_geolayer_field: indicate when there is name field collision what we do. Two option :
                                - "auto" : rename automatiquely the field
                                - a dict with this format : {
                                "metadata_a":
                                    {old_field_name_a: new_field_name_a,
                                     old_filed_name_b: new_field_name_b ...},
                                "metadata_b:
                                    {old_field_name_c: new_field_name_c,
                                     old_filed_name_d: new_field_name_d ...},
                                }
    :return: the merged metadata
    """
    metadata_merged = copy.deepcopy(metadata_a)
    metadata_b = copy.deepcopy(metadata_b)
    field_name_filter_a = value_to_iterable_value(value=field_name_filter_a, output_iterable_type=list)
    field_name_filter_b = value_to_iterable_value(value=field_name_filter_b, output_iterable_type=list)

    # add new name to merge metadata
    metadata_merged["name"] = geolayer_name

    # clean index and matrix
    if 'index' in metadata_merged:
        del metadata_merged['index']
    if 'matrix' in metadata_merged:
        del metadata_merged['matrix']

    # drop useless field
    if field_name_filter_a is not None and metadata_merged.get('fields'):
        metadata_merged = drop_field_that_not_exists_in_metadata(
            metadata=metadata_merged,
            not_deleting_field_name_or_field_name_list=field_name_filter_a
        )
    if field_name_filter_b is not None and metadata_b.get('fields'):
        metadata_b = drop_field_that_not_exists_in_metadata(
            metadata=metadata_b,
            not_deleting_field_name_or_field_name_list=field_name_filter_b
        )

    # rename field if necessary
    rename_field_correspondance = {}
    if rename_geolayer_field != 'auto':
        for metadata_name, field_to_rename_dict in rename_geolayer_field.items():
            if metadata_name == 'metadata_a':
                metadata_merged, rename_field_correspondance = _merge_metadata_rename_field(
                    metadata=metadata_merged,
                    metadata_name=metadata_name,
                    field_to_rename_dict=field_to_rename_dict,
                    rename_field_correspondance=rename_field_correspondance)

            elif metadata_name == 'metadata_b':
                metadata_b, rename_field_correspondance = _merge_metadata_rename_field(
                    metadata=metadata_b,
                    metadata_name=metadata_name,
                    field_to_rename_dict=field_to_rename_dict,
                    rename_field_correspondance=rename_field_correspondance)
            else:
                raise Exception(variable_wrong_formatting.format(variable_name="rename_geolayer_field"))

    # add fields in metadata
    for key, value in metadata_b.items():
        if key == 'fields':
            for geolayer_b_field_name, geolayer_b_field_metadata in metadata_b[key].items():
                if 'fields' in metadata_merged:
                    if metadata_merged['fields'].get(geolayer_b_field_name):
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
                            if 'metadata_b' not in rename_field_correspondance:
                                rename_field_correspondance['metadata_b'] = {}
                            rename_field_correspondance['metadata_b'][geolayer_b_field_name] = new_field_name
                        else:
                            if geolayer_b_field_name in metadata_merged['fields']:
                                raise Exception(field_exists.format(field_name=geolayer_b_field_name))
                    else:
                        new_field_name = geolayer_b_field_name
                else:
                    # add fields key in metadata
                    metadata_merged['fields'] = {}
                    new_field_name = geolayer_b_field_name

                # create new field in metadata
                metadata_merged['fields'][new_field_name] = dict(geolayer_b_field_metadata)
                # reorder index
                metadata_merged['fields'][new_field_name]['index'] = len(metadata_merged['fields']) - 1

        # update geometry ref if necessary
        if key == 'geometry_ref':
            if geometry_ref == 'metadata_b':
                metadata_merged['geometry_ref'] = copy.deepcopy(metadata_b['geometry_ref'])

    return {'metadata': metadata_merged, 'fields_correspondance': rename_field_correspondance}


def merge_feature(feature_a, feature_b, merge_metadata=None, fields_correspondance=None):
    """
    """
    pass