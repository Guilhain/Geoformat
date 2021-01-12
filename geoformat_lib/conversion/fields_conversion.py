import copy
import datetime
import string

from geoformat_lib.conf.format_variable import value_to_iterable_value

from geoformat_lib.filter.feature import feature_filter

from geoformat_lib.geoprocessing.geoparameters.bbox import bbox_union
from geoformat_lib.geoprocessing.connectors.predicates import bbox_intersects_bbox
from geoformat_lib.conversion.feature_conversion import feature_serialize
from geoformat_lib.conversion.geometry_conversion import geometry_to_bbox

python_type_to_field_type = {
    str: 'String',
    (str, list): 'StringList',
    float: 'Real',
    (float, list): 'RealList',
    int: 'Integer',
    (int, list): 'IntegerList',
    datetime.date: 'Date',
    datetime.time: 'Time',
    datetime.datetime: 'DateTime',
    bytes: 'Binary',
    bool: 'Boolean',
}

geoformat_field_type_to_python_type = {
    'Integer': int,
    'IntegerList': int,
    'Real': float,
    'RealList': float,
    'String': str,
    'StringList': str,
    'Binary': bytes,
    'Date': datetime.date,
    'Time': datetime.time,
    'DateTime': datetime.datetime,
    'Boolean': bool
}

recast_black_list = {
    'Integer': {'Binary', 'Date', 'Time', 'DateTime'},
    'IntegerList': {'Real', 'Integer', 'Binary', 'Date', 'Time', 'DateTime', 'Boolean'},
    'Real': {'Binary', 'Date', 'Time', 'DateTime'},
    'RealList': {'Integer', 'Real', 'Binary', 'Date', 'Time', 'DateTime', 'Boolean'},
    'String': {'Date', 'Time', 'DateTime'},
    'StringList': {'Integer', 'Real', 'Binary', 'Date', 'Time', 'DateTime', 'Boolean'},
    'Date': {'Integer', 'IntegerList', 'Real', 'RealList', 'Binary', 'Time', 'DateTime'},
    'Time': {'Integer', 'IntegerList', 'Real', 'RealList', 'Binary', 'Date', 'DateTime'},
    'DateTime': {'Integer', 'IntegerList', 'Real', 'RealList', 'Binary'},
    'Binary': {'Integer', 'IntegerList', 'Real', 'RealList', 'Date', 'Time', 'DateTime'},
    'Boolean': {'IntegerList', 'RealList', 'StringList', 'Date', 'Time', 'DateTime'}
}


ogr_cod_field_type_to_geoformat_field_type = {
    0: 'Integer',
    1: 'IntegerList',
    2: 'Real',
    3: 'RealList',
    4: 'String',
    5: 'StringList',
    6: 'String',  # WideString
    7: 'StringList',  # WideStringList
    8: 'Binary',
    9: 'Date',
    10: 'Time',
    11: 'DateTime'
}

field_metadata_width_required = {'Real', 'RealList', 'String', 'StringList'}
field_metadata_precision_required = {'Real', 'RealList'}


def is_hexadecimal(s):
    """
    Check if input string value is hexadecimal or not

    :param s: input string
    :return: True if hexadecimal / False if not hexadecimal
    """
    hex_digits = set(string.hexdigits)
    # if s is long, then it is faster to check against a set
    return all(c in hex_digits for c in s)


def features_geometry_ref_scan(
        geolayer_or_feature_list,
        geometry_type_filter=None,
        bbox_filter=None,
        extent=True,
):
    """
    Loop on each features on a geolayer or a list and deduce geometries metadata from it.

    :param geolayer_or_feature_list: geolayer or features list to scan
    :param geometry_type_filter: filter on geolayer_or_feature_list only geometry type sepcified on this variable
           (can be a list)
    :param bbox_filter: filter on features geometry that intersects bbox (can be a list)
    :param extent: if True add geolayer extent to geometry metadata
    :return: geometry scan result
    """
    # init
    geometry_type_filter = value_to_iterable_value(geometry_type_filter, set)
    if isinstance(bbox_filter, (list, tuple)):
        if isinstance(bbox_filter[0], (int, float)):
            bbox_filter = [bbox_filter]
    bbox_filter = value_to_iterable_value(bbox_filter, set)
    geometry_type_set = set([])

    # check if input data is geolayer or feature
    if isinstance(geolayer_or_feature_list, list):
        is_geolayer = False
        feature_list = geolayer_or_feature_list
    elif isinstance(geolayer_or_feature_list, dict):
        is_geolayer = True
        feature_list = geolayer_or_feature_list["features"]
    else:
        raise Exception('geolayer_or_feature_list must be a list of features or')

    extent_value = None
    for i, feature in enumerate(feature_list):
        if is_geolayer:
            feature = geolayer_or_feature_list["features"][feature]

        # check if geometry
        if "geometry" in feature:
            geometry = feature["geometry"]
            # get geometry type
            geometry_type = geometry['type']

            # check geometry type
            if geometry_type_filter:
                # if geometry not in geometry_type_filter we loop on next feature
                if geometry_type not in geometry_type_filter:
                    continue

            # check bbox
            if bbox_filter:
                if "bbox" in geometry:
                    feature_bbox = geometry['bbox']
                else:
                    feature_bbox = geometry_to_bbox(geometry)

                geometry_in_bbox = False
                # loop on each bbox from bbox_filter
                for bbox in bbox_filter:
                    if bbox_intersects_bbox(bbox, feature_bbox):
                        geometry_in_bbox = True
                        break

                # if geometry not in bbox we loop on next feature
                if geometry_in_bbox is False:
                    continue

            # add geometry type in geometry_type_set
            geometry_type_set.update([geometry_type])

            # if extent option in True
            if extent:
                if 'bbox' in feature:
                    bbox = feature['bbox']
                else:
                    bbox = geometry_to_bbox(geometry)
                # compute extent
                if extent_value:
                    extent_value = bbox_union(bbox, extent_value)
                else:
                    extent_value = bbox

    # create geometry ref metadata dict
    if not geometry_type_set:
        geometry_type_set = None

    geometry_return = {'type': geometry_type_set, 'extent': extent_value}

    return geometry_return


def geometries_scan_to_metadata(
    geometry_scan,
    crs=None,
    extent=True,
):
    """
    Crete geometry metadata dict from geometry scan get from features_geometry_ref_scan.

    :param geometry_scan: result from features_geometry_ref_scan function
    :param crs: coordinates reference system of features contains in geolayer
    :param extent: if True add extent geolyer to geometry metadata
    :return: geometry metadata
    """
    if geometry_scan['type']:
        geometry_metadata = {'type': geometry_scan['type']}
        if extent and 'extent' in geometry_scan:
            if geometry_scan['extent']:
                geometry_metadata['extent'] = geometry_scan['extent']
        if crs:
            geometry_metadata['crs'] = crs
    else:
        geometry_metadata = None

    return geometry_metadata


def features_fields_type_scan(
        geolayer_or_feature_list,
        field_name_filter=None,
        try_to_force_type=False,
        fields_index=True
):
    """
    Loop on each features on a geolayer or a list and deduce fields metadata from it.

    :param geolayer_or_feature_list: geolayer_or_feature_list: geolayer or features list to scan
    :param field_name_filter: filter only on sprecified field_name (can be a list)
    :param try_to_force_type: option that can force the Type of value on geolayer or features list
    :param fields_index: if True add field index position on field_name contians in geolayer or features list
    :return: fields scan result
    """

    def define_field_type(field_dict, field_value, field_try_to_force_type=False):
        """
        Return from a given list deduce type of data's in it.
        To work this function need field dict that is the summary of all data type for the field

        :param field_dict: field's dictionary that type you want to know
        :param field_value: value_to_force in field
        :param field_try_to_force_type:
        :return: return edited field_dict with parameters that we deduce from field_value
        """

        def force_value(value_to_force, force_type):
            """
            This function force a given value to an other type.
            If type is incompatible function return None

            :param value_to_force: value to recast
            :param force_type:  type that we want to recast value
            :return: new value
            """

            try:
                forced_value = force_type(value_to_force)
                return forced_value
            except ValueError:
                return None
            except TypeError:
                return None

        # init variable
        values_in_list = False
        values_out_list = False

        if isinstance(field_value, (list, tuple, set)):
            values_in_list = True
            values_list = field_value
            if field_dict['field_list_width']:
                if len(str(field_value)) > field_dict['field_list_width']:
                    field_dict['field_list_width'] = len(str(field_value))
            else:
                field_dict['field_list_width'] = len(str(field_value))
        else:
            values_out_list = True
            values_list = [field_value]

        # loop on each value_to_force in list
        for value in values_list:
            # test if is None if try to force is True
            if field_try_to_force_type is True:
                if isinstance(value, str):
                    if value == '' or value.upper() == 'NULL' or value.upper() == 'NONE':
                        value = None
            # check if value is None
            if value is None:
                field_dict["none_value"] = True
            # if value is not None
            else:
                field_dict["not_none_value"] = True
                # determine value_to_force type
                value_type = type(value)
                field_dict['native_type'].update({value_type})
                test_hexadecimal = True
                # if try to force activate
                if field_try_to_force_type is True:
                    # we try to deduce if value_to_force is a list
                    iterable_value = False
                    if isinstance(value, str):
                        try:
                            eval_value = eval(value)
                            if isinstance(eval_value, (list, tuple, set)):
                                values_in_list = True
                                values_out_list = False
                                saving_native_type = set(field_dict['native_type'])
                                field_dict = define_field_type(field_dict=field_dict,
                                                               field_value=eval_value,
                                                               field_try_to_force_type=field_try_to_force_type)
                                # restore native type
                                field_dict['native_type'] = saving_native_type
                                iterable_value = True

                            if isinstance(eval_value, bytes):
                                field_dict['tmp_field_type'].update({bytes})
                                # we do not need to test hexadecimal for this value
                                test_hexadecimal = False

                            # for this two new value_to_force recast is necessary
                            field_dict['field_recast'] = True
                            float_value = None

                        except SyntaxError:
                            pass
                        except ValueError:
                            pass
                        except NameError:
                            pass

                    # if not iterable we can deduce type
                    if not iterable_value:
                        # datetime / date and time cannot be forced
                        if isinstance(value, (datetime.datetime, datetime.date, datetime.time)):
                            if isinstance(value, datetime.datetime) and isinstance(value, datetime.date):
                                field_dict["tmp_field_type"].update({datetime.datetime})
                            if isinstance(value, datetime.date) and not isinstance(value, datetime.datetime):
                                field_dict["tmp_field_type"].update({datetime.date})
                            if isinstance(value, datetime.time):
                                field_dict["tmp_field_type"].update({datetime.time})
                            # initialize float value_to_force
                            float_value = None
                        elif isinstance(value, bool):
                            field_dict["tmp_field_type"].update({bool})
                            float_value = None
                        else:
                            # if not float try to force in float
                            if value_type != float:
                                float_value = force_value(value, float)
                                if float_value is None:
                                    field_dict["tmp_field_type"].update({float})
                            else:
                                float_value = value
                            # try to int
                            int_value = force_value(value, int)
                            if int_value is None:
                                field_dict["tmp_field_type"].update({int})
                            # if there is a difference between float and int value_to_force then value_to_force cannot
                            # be int
                            elif abs(float_value - int_value) != 0:
                                field_dict["tmp_field_type"].update({int})

                            # for bytes value
                            if value_type is bytes:
                                field_dict["tmp_field_type"].update({bytes})

                # if not try to force
                else:
                    # str
                    if isinstance(value, str):
                        field_dict["tmp_field_type"].update({str})
                    # float
                    elif isinstance(value, float):
                        field_dict["tmp_field_type"].update({float})
                    # int
                    elif isinstance(value, int):
                        # if bool
                        if isinstance(value, bool):
                            field_dict["tmp_field_type"].update({bool})
                        else:
                            field_dict["tmp_field_type"].update({int})
                            # int_size = sys.getsizeof(value)
                            # if int_size > field_dict["type_int_bits"]:
                            #     field_dict["type_int_bits"] = int_size
                    # date
                    elif isinstance(value, datetime.time):
                        field_dict["tmp_field_type"].update({datetime.time})
                    elif isinstance(value, datetime.datetime) and isinstance(value, datetime.date):
                        field_dict["tmp_field_type"].update({datetime.datetime})
                    elif isinstance(value, datetime.date) and not isinstance(value, datetime.datetime):
                        field_dict["tmp_field_type"].update({datetime.date})
                    # bytes
                    elif isinstance(value, bytes):
                        field_dict["tmp_field_type"].update({bytes})
                    # iterable for iterable values in iterable values
                    if isinstance(value, (list, tuple, set)):
                        values_in_list = True
                        values_out_list = False
                        field_dict = define_field_type(field_dict=field_dict,
                                                       field_value=value,
                                                       field_try_to_force_type=field_try_to_force_type)

                # define if str is always hexadecimal
                if isinstance(value, str):
                    if (field_dict['str_is_always_hexadecimal'] is None or field_dict[
                        'str_is_always_hexadecimal'] is True) and test_hexadecimal is True:
                        field_dict['str_is_always_hexadecimal'] = is_hexadecimal(value)
                    field_dict["tmp_field_type"].update({str})

                # Define width
                width_value = len(str(value))
                if width_value > field_dict["field_width"]:
                    field_dict["field_width"] = width_value

                # Define precision
                if field_try_to_force_type is False:
                    float_value = value
                if isinstance(float_value, float):
                    after_comma_values = str(value).split(".")[-1]
                    if after_comma_values == '0':
                        precision_value = 0
                    else:
                        precision_value = len(after_comma_values)

                    if precision_value > field_dict["field_precision"]:
                        field_dict["field_precision"] = precision_value

            # if list or not
            if values_in_list is True and field_dict["values_in_list"] is False:
                field_dict["values_in_list"] = True

            if values_out_list is True and field_dict["values_out_list"] is False:
                field_dict["values_out_list"] = True

        return field_dict

    def loop_on_each_features(
        _geolayer_or_feature_list,
        _is_geolayer,
        _scan_field_name_for_each_feature,
        _field_name_list
    ):
        """
        Loop on each feature (in feature_list or geolayer).

        :param _geolayer_or_feature_list: list of all features or geolayer
        :param _is_geolayer: True if _feature_list is geolayer / False if feature_list.
        :param _scan_field_name_for_each_feature: is True all field name in features will be scan.
        :param _field_name_list: field name list that we want to scan on geolayer or feature list.
        :return: result from fields scan of each features
        """

        # init output values
        fields_scan = {}
        field_index = 0
        fields_name_set = set()

        # loop on each features
        for i, feature in enumerate(_geolayer_or_feature_list):
            if _is_geolayer:
                feature = geolayer_or_feature_list["features"][feature]
            if "attributes" in feature:
                # if we loop on each field in feature, we get all fields in feature
                if _scan_field_name_for_each_feature:
                    _field_name_list = feature["attributes"].keys()

                # we loop on feature's fields
                # if field does not exists in fields_name_set we create it enter in fields_scan
                for i_field, field_name_filter in enumerate(_field_name_list):
                    # first apparition initialise dico
                    if field_name_filter not in fields_name_set:
                        fields_name_set.update({field_name_filter})
                        fields_scan[field_name_filter] = {
                            "values_in_list": False,
                            "values_out_list": False,
                            "field_list": False,
                            "tmp_field_type": set(),
                            "field_type": None,
                            "field_width": 0,
                            "field_list_width": None,
                            "field_precision": 0,
                            "none_value": False,
                            "not_none_value": False,
                            "field_index": field_index,
                            "field_recast": False,
                            "native_type": set(),
                            "force_type": False,
                            "str_is_always_hexadecimal": None
                        }
                        # if we create a new field_name in dict not at first feature that means
                        # that for the previous entities the value of the field was None.
                        if i != 0:
                            fields_scan[field_name_filter]['none_value'] = True
                        if try_to_force_type is True:
                            fields_scan[field_name_filter]['force_type'] = True
                        # save field field_index
                        field_index += 1

                    # if field_name is in feature we deduce type of field value
                    if field_name_filter in feature["attributes"]:
                        feature_field_value = feature["attributes"][field_name_filter]
                        fields_scan[field_name_filter] = define_field_type(field_dict=fields_scan[field_name_filter],
                                                                           field_value=feature_field_value,
                                                                           field_try_to_force_type=try_to_force_type)
                    else:
                        fields_scan[field_name_filter]['none_value'] = True

                # test if missing field name
                if _scan_field_name_for_each_feature:
                    missing_field_name_set = (fields_name_set.difference(_field_name_list))
                    if missing_field_name_set:
                        for missing_field_name in missing_field_name_set:
                            fields_scan[missing_field_name]['none_value'] = True

        return fields_scan

    def deduce_fields_type_from_raw_metadata(_feature_list_fields_scan, _try_to_force_type):
        """
        From raw metadata result deduce field type.

        :param _feature_list_fields_scan: raw metadata dict
        :param _try_to_force_type: True if you want force type value
        :return: raw metadata dict with feature type in it.
        """
        # deduce output field type
        for _field_name_filter in _feature_list_fields_scan:
            if _try_to_force_type is True:
                # WARNING
                # When _try_to_force_type is TRUE
                # types stored in 'tmp_field_type' can contains types that are NOT compatible with data thus we
                # can DEDUCE the type.
                if _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:

                    str_force = True
                    field_type_set = {}
                    # numeric fields (float and int)
                    if float not in _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] and int in \
                            _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:
                        field_type_set = {float}
                        str_force = False

                    if int not in _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:
                        field_type_set = {int}
                        _feature_list_fields_scan[_field_name_filter]['field_precision'] = 0
                        str_force = False

                    # bytes
                    if bytes in _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] and float in \
                            _feature_list_fields_scan[_field_name_filter][
                                'tmp_field_type'] and int in _feature_list_fields_scan[_field_name_filter][
                        'tmp_field_type']:
                        # if there is other type in 'tmp_field_type' it must be str else we force to str
                        if _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] - {int, float, bytes} == {str} or _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] - {int, float, bytes} == set():
                            # if str is always hexadecimal then it's a bytes valid
                            if str in _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] and _feature_list_fields_scan[_field_name_filter]['str_is_always_hexadecimal'] is False:
                                str_force = True
                            else:
                                field_type_set = {bytes}
                                str_force = False
                        else:
                            str_force = True
                    # bytes 2 (if data is only hexadecimal but not integer only)
                    if _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] - {float, str, int} == set() and\
                            _feature_list_fields_scan[_field_name_filter]['str_is_always_hexadecimal'] is True and int not in field_type_set:
                        field_type_set = {bytes}
                        str_force = False

                    # datetime / date and time type
                    if len(_feature_list_fields_scan[_field_name_filter]['tmp_field_type']) == 1:
                        if _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:
                            if datetime.date in _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:
                                field_type_set = {datetime.date}
                                str_force = False
                            elif datetime.datetime in _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:
                                field_type_set = {datetime.datetime}
                                str_force = False
                            elif datetime.time in _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:
                                field_type_set = {datetime.time}
                                str_force = False
                            elif bool in _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:
                                field_type_set = {bool}
                                str_force = False

                    # define if value in list must be forced to str
                    if _feature_list_fields_scan[_field_name_filter]['values_in_list'] is True and \
                            _feature_list_fields_scan[_field_name_filter]['values_out_list'] is True:
                        str_force = True

                    # force in str
                    if str_force is True:
                        field_type_set = {str}

                    _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] = field_type_set

                else:
                    # for  integer value
                    if _feature_list_fields_scan[_field_name_filter]['not_none_value'] is True:
                        _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] = {int}
                        _feature_list_fields_scan[_field_name_filter]['field_precision'] = 0


            # if try_to_force is False
            else:
                if len(_feature_list_fields_scan[_field_name_filter]['tmp_field_type']) > 1:
                    _feature_list_fields_scan[_field_name_filter]['field_recast'] = True

                    if str in _feature_list_fields_scan[_field_name_filter]['tmp_field_type']:
                        _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] = {str}
                    else:
                        if bool in _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] and int in \
                                _feature_list_fields_scan[_field_name_filter][
                                    'tmp_field_type']:
                            _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] = {int}

                        if float in _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] and \
                                int in _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] and \
                                len(_feature_list_fields_scan[_field_name_filter]['tmp_field_type']) == 2:
                            _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] = {float}
                        else:
                            _feature_list_fields_scan[_field_name_filter]['tmp_field_type'] = {str}

        # Rescan all fields data and determine :
        # - deduce final type of data in field and delete field with only None value
        # - are on a list (only for str / int / float data)

        # write final type field and delete field with only None value ('reindex other field is necessary')
        for _field_name_filter, field_name_dict in _feature_list_fields_scan.items():
            # determine field type
            if field_name_dict['tmp_field_type']:
                field_type = list(field_name_dict['tmp_field_type'])[0]
                field_name_dict['field_type'] = field_type
            else:
                # for none type field
                field_name_dict['field_delete'] = True

        # list
        for _field_name_filter, field_name_dict in _feature_list_fields_scan.items():
            type_list = False
            if field_name_dict['field_type'] in {str, int, float}:
                if field_name_dict['values_in_list'] is True and field_name_dict['values_out_list'] is False:
                    type_list = True

            field_name_dict['field_list'] = type_list

        return _feature_list_fields_scan

    def check_field_to_delete(_feature_list_fields_scan):
        """
        Scan field scan result : add key 'field_delete' and deduce if field must be deleted or not

        :param _feature_list_fields_scan: fields scan dict
        :return: _feature_list_fields_scan with 'field_delete' key
        """
        for _field_name_filter, _field_name_dict in _feature_list_fields_scan.items():
            _field_name_dict['field_delete'] = False
            if _field_name_dict['none_value'] is True and _field_name_dict['not_none_value'] is False:
                _field_name_dict['field_delete'] = True

        return _feature_list_fields_scan

    def check_field_to_recast(_feature_list_fields_scan):
        """
        Scan field scan result : update key 'field_recast' and deduce if field must be recast or not

        :param _feature_list_fields_scan: fields scan dict
        :return:  _feature_list_fields_scan with 'field_recast' updated
        """

        # determine if field must be recast
        for _field_name_filter, _field_name_dict in _feature_list_fields_scan.items():
            if len(_field_name_dict['native_type']) > 1 or \
                    _field_name_dict['native_type'] != _field_name_dict['tmp_field_type']:
                _field_name_dict['field_recast'] = True
            if _field_name_dict['field_type'] in {str, int, float}:
                if _field_name_dict['values_in_list'] is True and _field_name_dict['values_out_list'] is True:
                    _field_name_dict['field_recast'] = True
            else:
                if _field_name_dict['values_in_list'] is True:
                    raise Exception('field_type must be change to str')

        return _feature_list_fields_scan

    # init input values
    # check if input data is geolayer or feature
    if isinstance(geolayer_or_feature_list, list):
        is_geolayer = False
        feature_list = geolayer_or_feature_list
    elif isinstance(geolayer_or_feature_list, dict):
        is_geolayer = True
        feature_list = geolayer_or_feature_list["features"]
    else:
        raise Exception('geolayer_or_feature_list must be a list of features or a Geolayer')

    scan_field_name_for_each_feature = True
    if field_name_filter:
        scan_field_name_for_each_feature = False
        field_name_list = value_to_iterable_value(field_name_filter, list)
    else:
        field_name_list = None

    # loop on each features and get raw metadata
    feature_list_fields_scan = loop_on_each_features(
        _geolayer_or_feature_list=feature_list,
        _is_geolayer=is_geolayer,
        _scan_field_name_for_each_feature=scan_field_name_for_each_feature,
        _field_name_list=field_name_list
    )

    # from raw metadata deduce field type
    feature_list_fields_scan = deduce_fields_type_from_raw_metadata(
        _feature_list_fields_scan=feature_list_fields_scan,
        _try_to_force_type=try_to_force_type
    )

    # check if field(s) must be delete
    feature_list_fields_scan = check_field_to_delete(_feature_list_fields_scan=feature_list_fields_scan)

    # check if field(s) must be recast or not
    feature_list_fields_scan = check_field_to_recast(_feature_list_fields_scan=feature_list_fields_scan)

    # clean output
    for field_name_filter, field_name_dict in feature_list_fields_scan.items():
        del field_name_dict['tmp_field_type']
        if fields_index is False:
            del field_name_dict['field_index']

    return feature_list_fields_scan


def update_field_index(fields_metadata, field_name, new_index):
    """
    This function allow to change field's index position.
    
    :param fields_metadata: geolayer fields metadata
    :param field_name: field_name that we want to re index
    :param new_index: new index
    :return: fields_metadata updated
    """
    output_fields_metadata = copy.deepcopy(fields_metadata)
    # check if field exists in output_fields_metadata
    if field_name in output_fields_metadata:
        # if "index" key is in output_fields_metadata
        if 'index' in output_fields_metadata[field_name]:
            field_name_original_index = output_fields_metadata[field_name]['index']
        # if not we create it
        else:
            for i_field, field_name_in_metadata in enumerate(output_fields_metadata):
                output_fields_metadata[field_name_in_metadata]['index'] = int(i_field)
                if field_name_in_metadata == field_name:
                    field_name_original_index = i_field

        if new_index != field_name_original_index:
            # check if new index is superior or equal than 0
            if new_index >= 0:
                # check if new index is not superior than existing
                if new_index < len(output_fields_metadata):
                    for i_field, (field_name_in_metadata, field_metadata) in enumerate(output_fields_metadata.items()):
                        # get index value for field_name_in_metadata / create it if not exists
                        field_name_in_metadata_idx = field_metadata['index']

                        # update index for field name
                        if field_name_in_metadata == field_name:
                            output_fields_metadata[field_name_in_metadata]['index'] = new_index
                        else:
                            # re index other fields
                            # minus index when field index is between field_name_original_index and new_index
                            if field_name_original_index < field_name_in_metadata_idx <= new_index:
                                output_fields_metadata[field_name_in_metadata]['index'] -= 1
                                field_name_in_metadata_idx -= 1

                            # plus indexes when field index is between new_index and field_name_original_index
                            if new_index <= field_name_in_metadata_idx < field_name_original_index:
                                output_fields_metadata[field_name_in_metadata]['index'] += 1
                else:
                    raise Exception('new index filed name cannot be superior to {nb_fields}'.format(
                        nb_fields=len(output_fields_metadata)-1))
            else:
                raise Exception('new index for field name {field_name} must be superior or equal than 0'.format(
                    field_name=field_name))
    else:
        raise Exception('field name {field_name} not exists'.format(field_name=field_name))

    return output_fields_metadata


def reorder_metadata_field_index_after_field_drop(fields_metadata, reorder_field_index):
    """
    This function is used when a field is deleted in a geolayer.

    Reorder "index" key in fields_metadata for step(s) specified in reorder_field_index.

    :param fields_metadata: field metadata from geolayer
    :param reorder_field_index: list that contains original index to delete field.
    :return: fields_metadata with field index reordered after field delete
    """

    # init reorder field index
    reorder_field_index = value_to_iterable_value(reorder_field_index, list)

    # sort index
    reorder_field_index.sort()
    # loop on each index
    for idx in reversed(reorder_field_index):
        for field_name, field_metadata in fields_metadata.items():
            if field_metadata['index'] > idx:
                field_metadata['index'] = field_metadata['index'] - 1

    return fields_metadata


def fields_scan_to_fields_metadata(fields_scan):
    """
    Deduce fields metadata from fields scan result.

    List of field's type and necessary keys :

        | type          | width    | precision | index    |
        |---------------|----------|-----------|----------|
        | 'Integer'     | None     | None      | Optional |
        | 'IntegerList' | None     | None      | Optional |
        | 'Real'        | Required | Required  | Optional |
        | 'RealList'    | Required | Required  | Optional |
        | 'String'      | Required | None      | Optional |
        | 'StringList'  | Required | None      | Optional |
        | 'Binary'      | None     | None      | Optional |
        | 'Date'        | None     | None      | Optional |
        | 'Time'        | None     | None      | Optional |
        | 'DateTime'    | None     | None      | Optional |
        | 'Boolean'     | None     | None      | Optional |

        example :
            field_metadata  = {
                'field_a': {'type': 'Integer', 'index': 0},
                'field_b': {'type': 'Real', 'width': 4, 'precision': 2, 'index': 1}
            }


    :param fields_scan: result of geolayer_fields_type_scan
    :return: geolayer fields metadata
    """
    # create fields metadata dict
    fields_metadata = {}

    # create field_name list ordered by 'field_index' in field_name data
    field_name_list = [None] * len(fields_scan)
    for i_field, (field_name, field_data) in enumerate(fields_scan.items()):
        # if "field_index" key in field_data we store field_name in field_name_list in 'field_index' order
        if 'field_index' in field_data:
            field_idx = field_data['field_index']
        else:
            field_idx = i_field
        field_name_list[field_idx] = field_name

    # loop on fields and create field metadata dict
    reorder_field_index = []
    for field_name in field_name_list:
        field_dict = fields_scan[field_name]
        if field_dict['field_delete'] is False:
            field_metadata_dict = {}
            # determine field type
            field_type = field_dict['field_type']
            field_type_key = field_type
            if field_dict['field_list'] is True:
                field_type_key = (field_type_key, list)
            # add data in field_metadata_dict
            # get type
            field_metadata_dict['type'] = python_type_to_field_type[field_type_key]
            # get width (if necessary)
            if field_type in {str, float}:
                field_metadata_dict['width'] = field_dict['field_width']
                # if we transform an list original to str (does not work with StringList type)
                if field_type is str and field_dict['field_list'] is False:
                    if field_dict['field_list_width'] and field_dict['field_list_width'] > field_dict['field_width']:
                        field_metadata_dict['width'] = field_dict['field_list_width']
            # get precision (if necessary)
            if field_type == float:
                field_metadata_dict['precision'] = field_dict['field_precision']
            # get field_index (if require)
            if 'field_index' in field_dict:
                field_metadata_dict['index'] = field_dict['field_index']

            # write field metadata in fields metadata
            fields_metadata[field_name] = field_metadata_dict

        else:
            # if field must be deleted and fields have an index (we have to reorder it)
            if 'field_index' in field_dict:
                reorder_field_index.append(field_dict['field_index'])

    # if we need to reorder field index
    if reorder_field_index:
        fields_metadata = reorder_metadata_field_index_after_field_drop(fields_metadata=fields_metadata,
                                                                        reorder_field_index=reorder_field_index)

    return fields_metadata


def recast_field(
    geolayer_to_recast,
    field_name_to_recast,
    recast_to_geoformat_type=None,
    rename_to=None,
    resize_width=None,
    resize_precision=None,
    reindex=None
):
    """
    This function allow to recast a field.

    :param geolayer_to_recast: geolayer that you want to recast
    :param field_name_to_recast: field name that we want to recast
    :param recast_to_geoformat_type: if you want to change field type enter a new field type
    :param rename_to: if you want rename field enter new field name
    :param resize_width: if you want to resize width enter new width
    :param resize_precision: if you want to change field precision enter new precision
    :param reindex: if you want to change field index position enter new index.
    :return: field recasted on geolayer
    """

    def recast_value(
            field_value,
            recast_value_to_python_type,
            resize_value_width,
            resize_value_precision,
    ):
        """
        Recast a typed value (field_value) to another typed (recast_to_type) value.

        :param field_value: field value in feature
        :param recast_value_to_python_type: recast field_value to python type
        :param resize_value_width: new width for value
        :param resize_value_precision: new precision for value
        :return: recast value
        """
        # put value in list
        if isinstance(field_value, list):
            field_value_list = field_value
            return_to_list = True
        else:
            field_value_list = [field_value]
            return_to_list = False

        for i_value, field_value in enumerate(field_value_list):
            field_value_type = type(field_value)
            # if value is a list we iterate overt it
            if field_value_type == list:
                field_value_list[i_value] = recast_value(field_value=field_value,
                                                         recast_value_to_python_type=recast_value_to_python_type)
            else:
                # we cannot retype a None value
                if field_value is not None:
                    # recast value
                    if field_value_type != recast_value_to_python_type:
                        if recast_value_to_python_type is bytes and field_value_type is str:
                            # if field_value is hexadecimal we convert it to bytes
                            if is_hexadecimal(field_value):
                                field_value = bytes.fromhex(field_value)
                            else:
                                field_value = eval(field_value)
                        elif recast_value_to_python_type is str and field_value_type is bytes:
                            # recast bytes to hexadecimal string
                            field_value = field_value.hex()
                        elif recast_value_to_python_type is datetime.date and field_value_type is datetime.datetime:
                            field_value = field_value.date()
                        elif recast_value_to_python_type is datetime.time and field_value_type is datetime.datetime:
                            field_value = field_value.time()
                        elif recast_value_to_python_type is bool and field_value_type is str and field_value.upper() == 'FALSE':
                            field_value = False
                        else:
                            try:
                                field_value = recast_value_to_python_type(field_value)
                            except ValueError:
                                raise ValueError('value : {field_value} is not compatible with '
                                                 '{recast_value_to_python_type} type'.format(
                                    field_value=field_value,
                                    recast_value_to_python_type=recast_value_to_python_type)
                                )

                    # change precision
                    if recast_value_to_python_type == float and resize_value_precision:
                        field_value = round(field_value, resize_value_precision)
                    # change width
                    if recast_value_to_python_type in {str, float} and resize_value_width:
                        if recast_value_to_python_type is float:
                            field_value = str(field_value)
                        field_value = field_value[:resize_value_width]
                        if recast_value_to_python_type is float:
                            field_value = float(field_value)

                # save value
                field_value_list[i_value] = field_value

        if return_to_list:
            output_value = field_value_list
        else:
            output_value = field_value_list[0]

        return output_value

    # update metadata
    geolayer_to_recast = copy.deepcopy(geolayer_to_recast)
    input_field_metadata = geolayer_to_recast['metadata']['fields'][field_name_to_recast]
    input_field_type = input_field_metadata['type']
    # check if recasting is compatible with actual type
    if recast_to_geoformat_type in recast_black_list[input_field_type]:
        raise Exception("Input type {input_type} cannot recast to {recast_type} type".format(
            input_type=input_field_type,
            recast_type=recast_to_geoformat_type
        ))

    if recast_to_geoformat_type is not None:
        output_field_metadata = {'type': recast_to_geoformat_type}
    else:
        output_field_metadata = {'type': input_field_metadata['type']}

    # width
    if output_field_metadata['type'] in {'Real', 'RealList', 'String', 'StringList'}:
        if resize_width is not None:
            output_field_metadata['width'] = resize_width
        else:
            if "width" in input_field_metadata:
                output_field_metadata['width'] = input_field_metadata['width']
                resize_width = output_field_metadata['width']
            else:
                raise Exception("resize_width must be filled for type : {data_type}".format(
                    data_type=output_field_metadata['type']))

    # precision
    if output_field_metadata['type'] in {'Real', 'RealList'}:
        if resize_precision is not None:
            output_field_metadata['precision'] = resize_precision
        else:
            if "precision" in input_field_metadata:
                output_field_metadata['precision'] = input_field_metadata['precision']
                resize_precision = output_field_metadata['precision']
            else:
                raise Exception(
                    "resize_precision must be filled for {data_type} type".format(
                        data_type=output_field_metadata['type']))

    # add index if exists
    if 'index' in input_field_metadata:
        output_field_metadata['index'] = input_field_metadata['index']

    # write output metadata in geolayer_to_recast
    if input_field_metadata != output_field_metadata:
        geolayer_to_recast['metadata']['fields'][field_name_to_recast] = output_field_metadata

    # re index
    if reindex is not None:
        output_fields_metadata = update_field_index(
            fields_metadata=geolayer_to_recast['metadata']['fields'],
            field_name=field_name_to_recast,
            new_index=reindex
        )
        geolayer_to_recast['metadata']['fields'] = output_fields_metadata

    # rename field in metadata
    if rename_to is not None:
        if rename_to in geolayer_to_recast['metadata']['fields']:
            raise Exception('field {rename_to} still exists on geolayer'.format(rename_to=rename_to))
        if rename_to != field_name_to_recast:
            geolayer_to_recast['metadata']['fields'][rename_to] = geolayer_to_recast['metadata']['fields'][
                field_name_to_recast]
            del geolayer_to_recast['metadata']['fields'][field_name_to_recast]


    # define python type to recast
    recast_to_python_type = geoformat_field_type_to_python_type[output_field_metadata['type']]

    # value in list or not
    if output_field_metadata['type'] in {'IntegerList', 'RealList', 'StringList'}:
        in_list = True
    else:
        in_list = False

    # loop over features
    for i_feat, feature in geolayer_to_recast['features'].items():
        # if attributes in feature
        if 'attributes' in feature:
            if field_name_to_recast in feature['attributes']:
                feature_field_name_value = feature['attributes'][field_name_to_recast]
                feature_field_name_type = type(feature_field_name_value)

                if feature_field_name_type == list:
                    # if value in list and output is not in list we have to recast value in str
                    if in_list is False:
                        feature_field_name_value = str(feature_field_name_value)
                else:
                    # if result must be in list
                    if in_list is True:
                        try:
                            eval_feature_field_name_value = eval(feature_field_name_value)
                        except (TypeError, NameError, ValueError):
                            eval_feature_field_name_value = [feature_field_name_value]

                        if isinstance(eval_feature_field_name_value, list):
                            feature_field_name_value = eval_feature_field_name_value
                        else:
                            feature_field_name_value = [feature_field_name_value]


                # recast value(s)
                feature_field_name_value = recast_value(field_value=feature_field_name_value,
                                                        recast_value_to_python_type=recast_to_python_type,
                                                        resize_value_width=resize_width,
                                                        resize_value_precision=resize_precision
                                                        )

                # saving recasting data
                feature['attributes'][field_name_to_recast] = feature_field_name_value

                # update field_name change
                if rename_to is not None:
                    feature['attributes'][rename_to] = feature['attributes'][field_name_to_recast]
                    del feature['attributes'][field_name_to_recast]

    return geolayer_to_recast


def drop_field(geolayer, field_name_to_drop):
    """
    This function allow to drop a field in geolayer.

    :param geolayer: input geolayer.
    :param field_name_to_drop: field name in geolayer to drop.
    :return: geolayer with field drop.
    """

    # initialize input
    field_name_to_drop = value_to_iterable_value(value=field_name_to_drop, output_iterable_type=list)
    reorder_field_index = []
    # delete field in metadata
    for field_name in field_name_to_drop:
        if field_name in geolayer['metadata']['fields']:
            if "index" in geolayer['metadata']['fields'][field_name]:
                reorder_field_index.append(geolayer['metadata']['fields'][field_name]['index'])
            # delete field
            del geolayer['metadata']['fields'][field_name]

    # reorder field index
    if reorder_field_index:
        geolayer['metadata']['fields'] = reorder_metadata_field_index_after_field_drop(
            fields_metadata=geolayer['metadata']['fields'],
            reorder_field_index=reorder_field_index
        )

    # delete field in features
    for i_feat, feature in geolayer['features'].items():
        if 'attributes' in feature:
            for field_name in field_name_to_drop:
                if field_name in feature['attributes']:
                    del feature['attributes'][field_name]

    return geolayer


def feature_list_to_geolayer(
        feature_list,
        geolayer_name,
        field_name_filter=None,
        force_field_conversion=False,
        geometry_type_filter=None,
        bbox_filter=None,
        bbox_extent=True,
        crs=None,
        serialize=False
):
    """
    Create a geolayer with an input feature list.

    :param feature_list: features list that we want to transform to geolayer.
    :param geolayer_name: name for geolayer.
    :param field_name_filter: field_name that we want to keep in geolayer (can be a list).
    :param force_field_conversion: True if you want to force value in field (can change field type) / False if you want
           to deduce field type without forcing field type.
    :param geometry_type_filter: keep only features with geometry type in this variable (can be a list).
    :param bbox_filter: keep only feature that intersects bbox (can be a list of bbox).
    :param bbox_extent: add "bbox" key in each features and "extent" key in geometry metadata.
    :param crs: coordinates spatial reference for geolayer.
    :param serialize: True if features in geolayer are serialized (can reduce performance) / False if not.
    :return: Return geolayer that contains features in feature_list depending on the options specified at the start
    of this function.
    """
    # initialize input variable
    feature_list = value_to_iterable_value(feature_list, list)
    field_name_filter = value_to_iterable_value(field_name_filter, list)
    geometry_type_filter = value_to_iterable_value(geometry_type_filter, list)
    if isinstance(bbox_filter, (list, tuple)):  # TODO remove when bbox will be an object
        if isinstance(bbox_filter[0], (int, float)):  # TODO remove when bbox will be an object
            bbox_filter = [bbox_filter]
    bbox_filter = value_to_iterable_value(bbox_filter, set)

    # initialize output variable
    # create empty _geolayer
    _geolayer = {
        "metadata": {
            "name": geolayer_name
        },
        "features": {

        }
    }

    # metadata
    # get fields metadata
    features_fields_scan = features_fields_type_scan(
        geolayer_or_feature_list=feature_list,
        field_name_filter=field_name_filter,
        try_to_force_type=force_field_conversion,
        fields_index=True
    )
    geolayer_fields_metadata = fields_scan_to_fields_metadata(
        fields_scan=features_fields_scan
    )

    # get geometry metadata
    features_geometries_scan = features_geometry_ref_scan(
        geolayer_or_feature_list=feature_list,
        geometry_type_filter=geometry_type_filter,
        bbox_filter=bbox_filter,
        extent=bbox_extent
    )
    geolayer_geometry_metadata = geometries_scan_to_metadata(
        geometry_scan=features_geometries_scan,
        crs=crs,
        extent=bbox_extent
    )

    # add metadata to _geolayer
    if geolayer_fields_metadata:
        _geolayer['metadata']['fields'] = geolayer_fields_metadata
    if geolayer_geometry_metadata:
        _geolayer['metadata']['geometry_ref'] = geolayer_geometry_metadata

    # add feature to _geolayer
    i_feat = 0
    for feature in feature_list:
        geolayer_feature = copy.deepcopy(feature)
        geolayer_feature = feature_filter(
            feature=geolayer_feature,
            field_name_filter=field_name_filter,
            geometry_type_filter=geometry_type_filter,
            bbox_filter=bbox_filter,
            bbox=bbox_extent
        )
        # if feature
        if geolayer_feature:
            # if feature must be serialized
            if serialize:
                geolayer_feature = feature_serialize(geolayer_feature)
            _geolayer['features'][i_feat] = geolayer_feature
            i_feat += 1

    # drop field if necessary
    if geolayer_fields_metadata:
        for field_name, field_dict in features_fields_scan.items():
            if field_dict['field_delete'] is True:
                _geolayer = drop_field(geolayer=_geolayer, field_name_to_drop=field_name)

    # recast field if necessary
    if geolayer_fields_metadata:
        for field_name, field_dict in features_fields_scan.items():
            if field_dict['field_recast'] is True:
                # define type to recast
                recast_to_type = _geolayer['metadata']['fields'][field_name]['type']
                # resize width to recast
                resize_width = None
                if 'width' in _geolayer['metadata']['fields'][field_name]:
                    resize_width = _geolayer['metadata']['fields'][field_name]['width']
                # resize precision to recast
                resize_precision = None
                if 'precision' in _geolayer['metadata']['fields'][field_name]:
                    resize_precision = _geolayer['metadata']['fields'][field_name]['precision']
                # recast field in _geolayer
                _geolayer = recast_field(
                    geolayer_to_recast=_geolayer,
                    field_name_to_recast=field_name,
                    recast_to_geoformat_type=recast_to_type,
                    resize_width=resize_width,
                    resize_precision=resize_precision
                )

    return _geolayer
