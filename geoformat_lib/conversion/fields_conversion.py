import sys
import datetime


def geolayer_fields_type_scan(geolayer, field_name=None, try_to_force_type=False):
    """
    WARNING
        if try_to_force is True : Date, Time and DateTime type cannot be forced
            # TODO for python 3.7 > we can use fromisoformat

    Binary / Date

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


    :param geolayer:
    :return:
    """

    def define_type_list(field_dict, values_list, try_to_force_type=False):
        """
        Return from a given list deduce type of data's in it.
        To work this function need field dict that is the summary of all data type for the field


        :param field_dict:
        :param values_list:
        :param try_to_force_type:
        :return:
        """

        def force_value(value, force_type):
            """
            This function force a given value to a forced type.
            If type is incompatible function return None

            :param value: value to recast
            :param force_type:  type that we want to recast value
            :return: new value
            """

            try:
                forced_value = force_type(value)
                return forced_value
            except ValueError:
                return None
            except TypeError:
                return None


        # loop on each value in list
        for value in values_list:
            # test if is None if try to force is True
            if try_to_force_type is True:
                if isinstance(value, str):
                    if value == '' or value.upper() == 'NULL' or value.upper() == 'NONE':
                        value = None

            if value is None:
                field_dict["NoneValue"] = True
            # if value is not None value
            else:
                # determine value typefield_dict
                value_type = type(value)
                print(field_dict)
                field_dict['native_type'].update({value_type})
                print('first', value_type, value)
                # if try to force activate
                if try_to_force_type is True:


                    # we try to deduce if value is a list
                    iterable_value = False
                    if isinstance(value, str):
                        try:
                            print(value_type, value)
                            list_value = eval(value)
                            if isinstance(list_value, (list, tuple, set)):
                                print('iterable')
                                field_dict['list'] = True
                                saving_native_type = set(field_dict['native_type'])
                                field_dict = define_type_list(field_dict=field_dict, values_list=list_value,
                                                              try_to_force_type=try_to_force_type)
                                #restore native type
                                field_dict['native_type'] = saving_native_type
                                field_dict['recast_field'] = True
                                iterable_value = True
                                float_value = None
                        except SyntaxError:
                            pass
                        except ValueError:
                            # for bytes data
                            pass
                        except NameError:
                            pass

                    # if not iterable we can deduce type
                    if not iterable_value:
                        # datetime / date and time cannot be forced
                        if isinstance(value, (datetime.datetime, datetime.date, datetime.time)):
                            if isinstance(value, datetime.datetime) and isinstance(value, datetime.date):
                                field_dict["type_field"].update({datetime.datetime})
                            if isinstance(value, datetime.date) and not isinstance(value, datetime.datetime):
                                field_dict["type_field"].update({datetime.date})
                            if isinstance(value, datetime.time):
                                field_dict["type_field"].update({datetime.time})
                            # initialize float value
                            float_value = None
                        else:
                            # if not float try to force in float
                            if value_type != float:
                                float_value = force_value(value, float)
                                if float_value is None:
                                    field_dict["type_field"].update({float})
                            else:
                                float_value = value
                                # else:
                                #     # TODO verify because I'm not sure (recast must may be do add the end of the loop)
                                #     if field_dict['recast_field'] is False:
                                #         field_dict['recast_field'] = True
                            # try to int
                            int_value = force_value(value, int)
                            print('ici', int_value, float_value)
                            if int_value is None:
                                field_dict["type_field"].update({int})
                            # if there is a difference between float and int value then value cannot be int
                            elif abs(float_value - int_value) != 0:
                                field_dict["type_field"].update({int})
                            else:
                                # if field_dict['recast_field'] is False:
                                #     field_dict['recast_field'] = True
                                int_size = sys.getsizeof(value)
                                if field_dict["type_int_bits"] < int_size:
                                    field_dict["type_int_bits"] = int_size

                            # try to binary
                            if value_type != bytes:
                                print('la', type(value), bytes(value))
                                bin_value = force_value(value, bytes)
                                print(bin_value)
                                if bin_value:
                                    print('oki')
                                    field_dict["type_field"].update({bytes})
                                # else:
                                #     if field_dict['recast_field'] is False:
                                #         field_dict['recast_field'] = True
                            else:
                                field_dict["type_field"].update({bytes})

                # if not try to force
                else:
                    # str
                    if isinstance(value, str):
                        field_dict["type_field"].update({str})
                    # float
                    elif isinstance(value, float):
                        field_dict["type_field"].update({float})
                    # int
                    elif isinstance(value, int):
                        field_dict["type_field"].update({int})
                        int_size = sys.getsizeof(value)
                        if int_size > field_dict["type_int_bits"]:
                            field_dict["type_int_bits"] = int_size
                    # date
                    elif isinstance(value, datetime.time):
                        field_dict["type_field"].update({datetime.time})
                    elif isinstance(value, datetime.datetime) and isinstance(value, datetime.date):
                        field_dict["type_field"].update({datetime.datetime})
                    elif isinstance(value, datetime.date) and not isinstance(value, datetime.datetime):
                        field_dict["type_field"].update({datetime.date})
                    # bytes
                    elif isinstance(value, bytes):
                        field_dict["type_field"].update({bytes})
                    # iterable
                    if isinstance(value, (list, tuple, set)):
                        field_dict = define_type_list(field_dict, value)

                # TODO : may be add condition if not iterable
                # BOOL cannot be force
                if isinstance(value, bool):
                    field_dict["type_field"].update({bool})

                # Define width
                width_value = len(str(value))
                if width_value > field_dict["type_width"]:
                    field_dict["type_width"] = width_value

                # Define precision
                if try_to_force_type is False:
                    float_value = value
                if isinstance(float_value, float):
                    after_comma_values = str(value).split(".")[-1]
                    if after_comma_values == '0':
                        precision_value = 0
                    else:
                        precision_value = len(after_comma_values)

                    if precision_value > field_dict["type_precision"]:
                        field_dict["type_precision"] = precision_value

        return field_dict


    # init values
    fields_scan = {}
    field_index = 0

    if field_name:
        if isinstance(field_name, str):
            field_name_list = [field_name]
        elif isinstance(field_name, (list, tuple, set)):
            field_name_list = list(field_name)
        else:
            print('field_name must be string value or list')
    else:
        field_name_list = None

    # loop on each features
    for i_feat, feature in geolayer["features"].items():
        if "attributes" in feature:
            if not field_name_list:
                field_name_list = list(feature["attributes"].keys())
            for i_field, field_name in enumerate(field_name_list):
                # first apparition initialise dico
                if field_name not in fields_scan:
                    fields_scan[field_name] = {
                        "list": False,
                        "type_field": set(),
                        "type_int_bits": 0,
                        "type_width": 0,
                        "type_precision": 0,
                        "NoneValue": False,
                        "index": field_index,
                        "recast_field": False,
                        "native_type": set()
                    }
                    # if we create a new field_name in dict not at first feature that means
                    # that for the previous entities the value of the field was None.
                    if i_feat != 0:
                        fields_scan[field_name]['NoneValue'] = True
                    if try_to_force_type is True:
                        fields_scan[field_name]['force_type'] = True

                    field_index += 1


                ## Test value
                if field_name in  feature["attributes"]:
                    value = feature["attributes"][field_name]

                    if isinstance(value, (list, tuple, set)):
                        fields_scan[field_name]['list'] = True
                        fields_scan[field_name] = define_type_list(fields_scan[field_name], value, try_to_force_type)
                    else:
                        fields_scan[field_name] = define_type_list(fields_scan[field_name], [value], try_to_force_type)
                else:
                    fields_scan[field_name]['NoneValue'] = True

    if try_to_force_type:
        # write type correction
        for field_name in fields_scan:
            str_force = True
            type_field_set = {}
            print('la', fields_scan[field_name]['type_field'])
            if float not in fields_scan[field_name]['type_field'] and int in fields_scan[field_name]['type_field']:
                type_field_set = {float}
                str_force = False
            if int not in fields_scan[field_name]['type_field']:
                type_field_set = {int}
                fields_scan[field_name]['type_precision'] = 0
                str_force = False
            if bytes in fields_scan[field_name]['type_field'] and float in fields_scan[field_name]['type_field'] and \
                    int in fields_scan[field_name]['type_field'] and len(fields_scan[field_name]['type_field']) == 3:
                type_field_set = {bytes}
                str_force = False

            # datetime / date and time type
            if len(fields_scan[field_name]['type_field']) == 1:
                if datetime.date in fields_scan[field_name]['type_field']:
                    type_field_set = {datetime.date}
                    str_force = False
                elif datetime.datetime in fields_scan[field_name]['type_field']:
                    type_field_set = {datetime.datetime}
                    str_force = False
                elif datetime.time in fields_scan[field_name]['type_field']:
                    type_field_set = {datetime.time}
                    str_force = False

            # force in str
            if str_force is True:
                type_field_set = {str}

            fields_scan[field_name]['type_field'] = type_field_set
    
    # determine if field must be recast    
    for field_name, field_dict in fields_scan.items():
        if len(field_dict['native_type']) > 1 or field_dict['native_type'] != field_dict['type_field']:
            field_dict['recast_field'] = True

    return fields_scan


def fields_scan_to_fields_metadata(fields_scan):
    """
    Make translation between fields scan and metadata fields

    rules list(str(float(int(bool))

    :param fields_scan:
    :return:
    """
    # create final metadata dict
    metadata_dict = {}
    for field_name in fields_scan:

        # store all python types in each field
        type_value_list = []
        for type_value in fields_scan[field_name]["type_data"]:
            if fields_scan[field_name]["type_data"][type_value]:
                type_value_list.append(type_value)
        type_value_set = set(type_value_list)

        # initialize sub dict for field_name
        metadata_dict[field_name] = {
            "type": None,
            "width": 0,
            "precision": 0,
            "index": 0,
        }

        if None in type_value_set:
            pass
        if bool in type_value_set:
            metadata_dict[field_name]["type"] = 1
        if int in type_value_set:
            if fields_scan[field_name]["int_bits"] >= 64:
                metadata_dict[field_name]["type"] = 12
            else:
                metadata_dict[field_name]["type"] = 0
            metadata_dict[field_name]["width"] = fields_scan[field_name]["type_width"]
        if float in type_value_set:
            metadata_dict[field_name]["type"] = 2
            metadata_dict[field_name]["width"] = fields_scan[field_name]["type_width"]
            metadata_dict[field_name]["precision"] = fields_scan[field_name][
                "type_precision"
            ]
        if str in type_value_set:
            metadata_dict[field_name]["type"] = 4
            metadata_dict[field_name]["width"] = fields_scan[field_name]["type_width"]
        if list in type_value_set:
            type_list_set = fields_scan[field_name]["list"]["type_list"]
            if int in type_list_set:
                if fields_scan[field_name]["list"]["type_int_bits"] >= 64:
                    metadata_dict[field_name]["type"] = 13
                else:
                    metadata_dict[field_name]["type"] = 1
            if float in type_list_set:
                metadata_dict[field_name]["type"] = 3
            if str in type_list_set:
                metadata_dict[field_name]["type"] = 5

        # add index value
        metadata_dict[field_name]["index"] = fields_scan[field_name]["index"]

    return metadata_dict
