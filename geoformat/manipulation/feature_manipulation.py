import copy
from geoformat.conf.error_messages import field_exists

def rename_field_in_feature(feature, old_field_name, new_field_name):
    """
    Rename field in feature

    :param feature: input feature.
    :param old_field_name: actual name of field that we want to change.
    :param new_field_name: new field's name that we want to apply.
    :return: feature with field rename
    """
    feature = copy.deepcopy(feature)
    if feature_attributes := feature.get("attributes"):
        if old_field_name in feature_attributes:
            if new_field_name not in feature_attributes:
                feature_attributes[new_field_name] = feature_attributes[old_field_name]
                del feature_attributes[old_field_name]
            else:
                raise Exception(field_exists.format(field_name=new_field_name))

    return feature