import sys
import datetime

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

ogr_integer_to_field_type = {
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


def geolayer_fields_type_scan(geolayer, field_name=None, try_to_force_type=False, fields_index=True):
    """
    WARNING
        if try_to_force is True : Date, Time and DateTime type cannot be forced
            # TODO when python 3.7 > we can use fromisoformat

    when try_to_force_type is True type priority :
             list(str(float(int(bool))

    ####  Data Type
        # OFSTBoolean = 1
        # OFSTFloat32 = 3
        # OFSTInt16 = 2
        # OFSTNone = 0
        # OFTBinary = 8
        # OFTDate = 9
        # OFTDateTime = 11
        # OFTInteger = 0
        # OFTInteger64 = 12
        # OFTInteger64List = 13
        # OFTIntegerList = 1
        # OFTReal = 2
        # OFTRealList = 3
        # OFTString = 4
        # OFTStringList = 5
        # OFTTime = 10
        # OFTWideString = 6
        # OFTWideStringList = 7


    :param geolayer: Input geolayer
    :param field_name: (str/list) field_name that we want to scan. If none we scan all field given in geolayer's
    metadata
    :param try_to_force_type: True if we try to test an other type that given type for field
    :return: dict with field types paramaters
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

        values_in_list = False
        values_out_list = False

        if isinstance(field_value, (list, tuple, set)):
            values_in_list = True
            values_list = field_value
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

            if value is None:
                field_dict["NoneValue"] = True
            # if value is not None
            else:
                # determine value_to_force type
                value_type = type(value)
                field_dict['native_type'].update({value_type})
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

                            # for this two new value_to_force recast is necessary
                            field_dict['recast_field'] = True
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
                            else:
                                int_size = sys.getsizeof(value)
                                if field_dict["type_int_bits"] < int_size:
                                    field_dict["type_int_bits"] = int_size

                            # try to binary
                            if value_type != bytes:
                                bin_value = force_value(value, bytes)
                                if bin_value:
                                    field_dict["tmp_field_type"].update({bytes})
                            else:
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
                            int_size = sys.getsizeof(value)
                            if int_size > field_dict["type_int_bits"]:
                                field_dict["type_int_bits"] = int_size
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

    # init values
    fields_scan = {}
    field_index = 0

    scan_field_name_for_each_feature = True
    if field_name:
        scan_field_name_for_each_feature = False
        if isinstance(field_name, str):
            field_name_list = [field_name]
        elif isinstance(field_name, (list, tuple, set)):
            field_name_list = list(field_name)
        else:
            raise Exception('field_name must be string value or list')
    else:
        field_name_list = None

    # loop on each features
    fields_name_set = set()
    for i, i_feat in enumerate(geolayer["features"]):
        feature = geolayer["features"][i_feat]
        if "attributes" in feature:
            if scan_field_name_for_each_feature:
                field_name_list = feature["attributes"].keys()
            for i_field, field_name in enumerate(field_name_list):
                # first apparition initialise dico
                if field_name not in fields_name_set:
                    fields_name_set.update({field_name})
                    fields_scan[field_name] = {
                        "values_in_list": False,
                        "values_out_list": False,
                        "field_list": False,
                        "tmp_field_type": set(),
                        "field_type": None,
                        "type_int_bits": 0,
                        "field_width": 0,
                        "field_precision": 0,
                        "NoneValue": False,
                        "field_index": field_index,
                        "recast_field": False,
                        "native_type": set()
                    }
                    # if we create a new field_name in dict not at first feature that means
                    # that for the previous entities the value of the field was None.
                    if i != 0:
                        fields_scan[field_name]['NoneValue'] = True
                    if try_to_force_type is True:
                        fields_scan[field_name]['force_type'] = True
                    # save field field_index
                    field_index += 1

                # if field_name is in feature we deduce type of field value
                if field_name in feature["attributes"]:
                    feature_field_value = feature["attributes"][field_name]
                    fields_scan[field_name] = define_field_type(field_dict=fields_scan[field_name],
                                                                field_value=feature_field_value,
                                                                field_try_to_force_type=try_to_force_type)
                else:
                    fields_scan[field_name]['NoneValue'] = True

            # test if missing field name
            if scan_field_name_for_each_feature:
                missing_field_name_set = (fields_name_set.difference(field_name_list))
                if missing_field_name_set:
                    for missing_field_name in missing_field_name_set:
                        fields_scan[missing_field_name]['NoneValue'] = True

    # deduce output field type
    for field_name in fields_scan:
        if try_to_force_type is True:
            str_force = True
            field_type_set = {}
            if float not in fields_scan[field_name]['tmp_field_type'] and int in fields_scan[field_name]['tmp_field_type']:
                field_type_set = {float}
                str_force = False
            if int not in fields_scan[field_name]['tmp_field_type']:
                field_type_set = {int}
                fields_scan[field_name]['field_precision'] = 0
                str_force = False
            if bytes in fields_scan[field_name]['tmp_field_type'] and float in fields_scan[field_name]['tmp_field_type'] and \
                    int in fields_scan[field_name]['tmp_field_type'] and len(fields_scan[field_name]['tmp_field_type']) == 3:
                field_type_set = {bytes}
                str_force = False

            # datetime / date and time type
            if len(fields_scan[field_name]['tmp_field_type']) == 1:
                if datetime.date in fields_scan[field_name]['tmp_field_type']:
                    field_type_set = {datetime.date}
                    str_force = False
                elif datetime.datetime in fields_scan[field_name]['tmp_field_type']:
                    field_type_set = {datetime.datetime}
                    str_force = False
                elif datetime.time in fields_scan[field_name]['tmp_field_type']:
                    field_type_set = {datetime.time}
                    str_force = False
                elif bool in fields_scan[field_name]['tmp_field_type']:
                    field_type_set = {bool}
                    str_force = False

            if fields_scan[field_name]['values_in_list'] is True and fields_scan[field_name]['values_out_list'] is True:
                str_force = True

            # force in str
            if str_force is True:
                field_type_set = {str}

            fields_scan[field_name]['tmp_field_type'] = field_type_set

        # if try_to_force is False
        else:
            if len(fields_scan[field_name]['tmp_field_type']) > 1:
                fields_scan[field_name]['recast_field'] = True

                if str in fields_scan[field_name]['tmp_field_type']:
                    fields_scan[field_name]['tmp_field_type'] = {str}
                else:
                    if bool in fields_scan[field_name]['tmp_field_type'] and int in fields_scan[field_name][
                        'tmp_field_type']:
                        fields_scan[field_name]['tmp_field_type'] = {int}

                    if float in fields_scan[field_name]['tmp_field_type'] and \
                            int in fields_scan[field_name]['tmp_field_type'] and \
                            len(fields_scan[field_name]['tmp_field_type']) == 2:
                        fields_scan[field_name]['tmp_field_type'] = {float}
                    else:
                        fields_scan[field_name]['tmp_field_type'] = {str}

    # Rescan all fields data and determine :
    # - deduce final type of data in field and delete field with only None value
    # - are on a list (only for str / int / float datas)
    # - field's data must be recast

    # write final type field and delete field with only None value ('reindex other field is necessary')
    for field_name, field_name_dict in fields_scan.items():
        # field type
        print(field_name, field_name_dict['tmp_field_type'])
        if len(field_name_dict['tmp_field_type']) == 0:
            idx = field_name_dict['tmp_field_type']['field_index']
            print('None field', field_name, idx)

        field_type = list(field_name_dict['tmp_field_type'])[0]
        field_name_dict['field_type'] = field_type

    # list
    for field_name, field_name_dict in fields_scan.items():
        type_list = False
        if field_name_dict['field_type'] in {str, int, float}:
            if field_name_dict['values_in_list'] is True and field_name_dict['values_out_list'] is False:
                type_list = True
            # else:
            #     if field_name_dict['values_in_list'] is True and field_name_dict['values_out_list'] is True and \
            #             field_name_dict['recast_field']:
            #         print(field_name, field_name_dict['field_type'])
            #         print(field_name, '1 LIST', 'tRUE')
            #         type_list = True
        field_name_dict['field_list'] = type_list

    # determine if field must be recast
    for field_name, field_name_dict in fields_scan.items():
        if len(field_name_dict['native_type']) > 1 or field_name_dict['native_type'] != field_name_dict['tmp_field_type']:
            field_name_dict['recast_field'] = True
        if field_name_dict['field_type'] in {str, int, float}:
            if field_name_dict['values_in_list'] is True and field_name_dict['values_out_list'] is True:
                field_name_dict['recast_field'] = True
        else:
            if field_name_dict['values_in_list'] is True:
                raise('field_type must be change to str')

    # del non output key in dict
    for field_name, field_name_dict in fields_scan.items():
        del field_name_dict['tmp_field_type']
        if fields_index is False:
            del field_name_dict['field_index']

    return fields_scan


def fields_scan_to_fields_metadata(fields_scan):
    """
    Deduce fields metadata from fields scan result
        input fields_scan some of this keys :
            "field_type"
            "field_list"
            "field_width"
            "field_precision"
            "field_index"

    :param fields_scan: result of geolayer_fields_type_scan
    :return: geolayer fields metadata
    """

    fields_metadata = {}
    # create field_name list ordered by 'field_index' in field_name data
    field_name_list = [None] * len(fields_scan)
    for i_field, (field_name, field_data) in enumerate(fields_scan.items()):
        if 'field_index' in field_data:
            field_idx = field_data['field_index']
        else:
            field_idx = i_field
        field_name_list[field_idx] = field_name
    # loop on fields and create field metadata dict
    for field_name in field_name_list:
        field_metadata_dict = {}
        field_dict = fields_scan[field_name]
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
        # get precision (if necessary)
        if field_type == float:
            field_metadata_dict['precision'] = field_dict['field_precision']
        # get field_index (if require)
        if 'field_index' in field_dict:
            field_metadata_dict['index'] = field_dict['field_index']

        # write field metadata in fields metadata
        fields_metadata[field_name] = field_metadata_dict

    return fields_metadata


def fields_scan_to_geolayers_field_recasting(fields_scan, geolayer):
    """

    :param fields_scan:
    :param geolayer:
    :return:
    """


if __name__ == '__main__':

    fields_scan = {
            "field_integer": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": float,
                "type_int_bits": 0,
                "field_width": 6,
                "field_precision": 0,
                "NoneValue": False,
                "field_index": 0,
                "recast_field": False,
                "native_type": {float},
            },
            "field_integer_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "type_int_bits": 28,
                "field_width": 12,
                "field_precision": 0,
                "NoneValue": False,
                "field_index": 1,
                "recast_field": True,
                "native_type": {str, int, float},
            },
            "field_real": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "type_int_bits": 28,
                "field_width": 7,
                "field_precision": 0,
                "NoneValue": False,
                "field_index": 2,
                "recast_field": True,
                "native_type": {str, int},
            },
            "field_real_list": {
                "values_in_list": True,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "type_int_bits": 28,
                "field_width": 19,
                "field_precision": 0,
                "NoneValue": False,
                "field_index": 3,
                "recast_field": True,
                "native_type": {str, int},
            },
            "field_string": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "type_int_bits": 0,
                "field_width": 26,
                "field_precision": 0,
                "NoneValue": True,
                "field_index": 4,
                "recast_field": True,
                "native_type": {str, datetime.datetime},
            },
            "field_date": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.date,
                "type_int_bits": 0,
                "field_width": 10,
                "field_precision": 0,
                "NoneValue": True,
                "field_index": 5,
                "recast_field": False,
                "native_type": {datetime.date},
            },
            "field_time": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "type_int_bits": 0,
                "field_width": 15,
                "field_precision": 0,
                "NoneValue": False,
                "field_index": 6,
                "recast_field": True,
                "native_type": {str, datetime.time},
            },
            "field_binary": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "type_int_bits": 0,
                "field_width": 201,
                "field_precision": 0,
                "NoneValue": True,
                "field_index": 7,
                "recast_field": True,
                "native_type": {str, bytes},
            },
            "field_boolean": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "type_int_bits": 28,
                "field_width": 5,
                "field_precision": 0,
                "NoneValue": False,
                "field_index": 8,
                "recast_field": True,
                "native_type": {bool, int},
            },
            "field_string_list": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": str,
                "type_int_bits": 0,
                "field_width": 16,
                "field_precision": 0,
                "NoneValue": True,
                "field_index": 9,
                "recast_field": False,
                "native_type": {str},
            },
            "field_datetime": {
                "values_in_list": False,
                "values_out_list": True,
                "field_list": False,
                "field_type": datetime.datetime,
                "type_int_bits": 0,
                "field_width": 26,
                "field_precision": 0,
                "NoneValue": True,
                "field_index": 10,
                "recast_field": False,
                "native_type": {datetime.datetime},
            },
        }
    fields_metadata = fields_scan_to_fields_metadata(fields_scan)
    print(fields_metadata)
