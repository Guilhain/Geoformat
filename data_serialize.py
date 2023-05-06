import struct
import datetime
from geoformat.conversion.metadata_conversion import (
    get_field_name_list_ordered_by_i_field
)

from tests.data.geolayers import geolayer_attributes_only_feature_clean

field_type_to_byte_code = {
    "Integer": b"\x00\x00\x00\x00\x00\x00\x00\x01",
    "IntegerList": b"\x00\x00\x00\x00\x00\x00\x00\x02",
    "Real": b"\x00\x00\x00\x00\x00\x00\x00\x03",
    "RealList": b"\x00\x00\x00\x00\x00\x00\x00\x04",
    "String": b"\x00\x00\x00\x00\x00\x00\x00\x05",
    "StringList": b"\x00\x00\x00\x00\x00\x00\x00\x06",
    "Binary": b"\x00\x00\x00\x00\x00\x00\x00\x07",
    "Date": b"\x00\x00\x00\x00\x00\x00\x00\x08",
    "Time": b"\x00\x00\x00\x00\x00\x00\x00\t",
    "DateTime": b"\x00\x00\x00\x00\x00\x00\x00\n",
    "Boolean": b"\x00\x00\x00\x00\x00\x00\x00\x0b",
}

bytes_code_to_field_type = {
    b"\x00\x00\x00\x00\x00\x00\x00\x01": "Integer",
    b"\x00\x00\x00\x00\x00\x00\x00\x02": "IntegerList",
    b"\x00\x00\x00\x00\x00\x00\x00\x03": "Real",
    b"\x00\x00\x00\x00\x00\x00\x00\x04": "RealList",
    b"\x00\x00\x00\x00\x00\x00\x00\x05": "String",
    b"\x00\x00\x00\x00\x00\x00\x00\x06": "StringList",
    b"\x00\x00\x00\x00\x00\x00\x00\x07": "Binary",
    b"\x00\x00\x00\x00\x00\x00\x00\x08": "Date",
    b"\x00\x00\x00\x00\x00\x00\x00\t": "Time",
    b"\x00\x00\x00\x00\x00\x00\x00\n": "DateTime",
    b"\x00\x00\x00\x00\x00\x00\x00\x0b": "Boolean",
}

field_type_to_byte_type = {
    "Integer": "q",
    "IntegerList": "q",
    "Real": "d",
    "RealList": "d",
    "String": None,
    "StringList": None,
    "Binary": None,
    "Date": "HBB",
    "Time": "BBBH",
    "DateTime": "HBBBBBH",
    "Boolean": "?",
}

def get_byte_format(endianness, format_type):
    endian_format = ">" if endianness == "big" else "<"
    real_format = endian_format + format_type
    return real_format

def serialize_data(field_type, data, endianness):
    byte_format = get_byte_format(endianness=endianness, format_type=field_type_to_byte_type[field_type])
    serialized_data = serialize_data_list_raw(byte_format=byte_format, data_list=[data])
    return serialized_data

def deserialize_data(field_type, byte_data, endianness):
    byte_format = get_byte_format(endianness=endianness, format_type=field_type_to_byte_type[field_type])
    deserialized_data = deserialize_data_list_raw(byte_format=byte_format, byte_data=byte_data)[0]
    return deserialized_data

def serialize_data_list_with_nb_elem(field_type, data_list, endianness):
    # get the number of element in list
    nb_element = len(data_list)
    nb_element_byte_format = get_byte_format(endianness=endianness, format_type=field_type_to_byte_type["Integer"])

    # format the list element for struct
    field_format_type = field_type_to_byte_type[field_type] * nb_element
    data_list_byte_format = get_byte_format(endianness=endianness, format_type=field_format_type)

    # serialize data
    nb_element_serialized = serialize_data_list_raw(byte_format=nb_element_byte_format, data_list=[nb_element])[:8]
    data_list_serialized = serialize_data_list_raw(byte_format=data_list_byte_format, data_list=data_list)
    return b''.join([nb_element_serialized, data_list_serialized])

def deserialize_data_list_with_nb_elem(field_type, byte_data, endianness):
    len_int_list = deserialize_integer(byte_data=byte_data[:8], endianness=endianness)
    format_type = field_type_to_byte_type[field_type] * len_int_list
    byte_format = get_byte_format(endianness=endianness, format_type=format_type)
    list_value = list(deserialize_data_list_raw(byte_format=byte_format, byte_data=byte_data[8:]))

    return list_value

def serialize_data_list_raw(byte_format, data_list):
    return struct.pack(byte_format, *data_list)

def deserialize_data_list_raw(byte_format, byte_data):
    return struct.unpack(byte_format, byte_data)

def serialize_real(real_value, endianness="big"):
    return serialize_data(field_type='Real', data=real_value, endianness=endianness)

def serialize_real_list(real_list, endianness="big"):
    return serialize_data_list_with_nb_elem(field_type='RealList', data_list=real_list, endianness=endianness)

def deserialize_real(byte_data, endianness="big"):
    return deserialize_data(field_type='Real', byte_data=byte_data, endianness=endianness)

def deserialize_real_list(byte_data, endianness="big"):
    return deserialize_data_list_with_nb_elem(field_type='RealList', byte_data=byte_data, endianness=endianness)

def serialize_integer(int_value, endianness="big"):
    return serialize_data(field_type='Integer', data=int_value, endianness=endianness)

def serialize_integer_list(int_list, endianness="big"):
    return serialize_data_list_with_nb_elem(field_type='IntegerList', data_list=int_list, endianness=endianness)

def deserialize_integer(byte_data, endianness="big"):
    return deserialize_data(field_type='Integer', byte_data=byte_data, endianness=endianness)

def deserialize_integer_list(byte_data, endianness="big"):
    return deserialize_data_list_with_nb_elem(field_type='IntegerList', byte_data=byte_data, endianness=endianness)

def serialize_string(string_value):
    string_data = f"{len(string_value):08x}{string_value}"
    return string_data.encode("utf-8")

def serialize_string_list(string_list):
    string_data = f"{len(string_list):08x}" + "".join(
        [f"{len(s):08x}{s}" for s in string_list]
    )
    byte_data = string_data.encode("utf-8")
    return byte_data

def deserialize_string(byte_data):
    return byte_data[8:].decode("utf8")

def deserialize_string_list(byte_data):
    nb_data = int(byte_data[:8])
    string_data = deserialize_string(byte_data)
    string_list = [None] * nb_data
    for i in range(nb_data):
        length = int(string_data[:8], 16)
        begin = 8
        end = begin + length
        string_list[i] = string_data[begin:end]
        string_data = string_data[end:]
    return string_list

def serialize_boolean(boolean_value):
    byte_format = get_byte_format(endianness="big", format_type="?")
    return serialize_data_list_raw(byte_format=byte_format, data_list=[boolean_value])

def deserialize_boolean(byte_data):
    byte_format = get_byte_format(endianness="big", format_type="?")
    return deserialize_data_list_raw(
        byte_format=byte_format,
        byte_data=byte_data
    )[0]

def serialize_datetime(datetime_value, endianness="big"):
    data_list = []
    format_type = ""

    if isinstance(datetime_value, (datetime.datetime, datetime.date)):
        year, month, day = datetime_value.year, datetime_value.month, datetime_value.day
        data_list += [year, month, day]
        format_type += "HBB"
    if isinstance(datetime_value, (datetime.datetime, datetime.time)):
        hour, minute, second, microsecond = (
            datetime_value.hour,
            datetime_value.minute,
            datetime_value.second,
            datetime_value.microsecond,
        )
        data_list += [hour, minute, second, microsecond]
        format_type += "BBBH"

    byte_format = get_byte_format(endianness=endianness, format_type=format_type)
    serialize_datetime = serialize_data_list_raw(
        byte_format=byte_format, data_list=data_list
    )
    return serialize_datetime

def deserialize_datetime(byte_data, endianness="big"):
    byte_format = get_byte_format(endianness=endianness, format_type="HBBBBBH")
    unpacked_data = deserialize_data_list_raw(byte_format=byte_format, byte_data=byte_data)
    dt = datetime.datetime(*unpacked_data)
    return dt

def serialize_date(date_value, endianness="big"):
    return serialize_datetime(datetime_value=date_value, endianness=endianness)

def deserialize_date(byte_data, endianness="big"):
    byte_format = get_byte_format(endianness=endianness, format_type="HBB")
    unpacked_data = deserialize_data_list_raw(byte_format=byte_format, byte_data=byte_data)
    date_value = datetime.date(*unpacked_data)
    return date_value

def serialize_time(time_value, endianness="big"):
    return serialize_datetime(datetime_value=time_value, endianness=endianness)

def deserialize_time(byte_data, endianness="big"):
    byte_format = get_byte_format(endianness=endianness, format_type="BBBH")
    unpacked_data = deserialize_data_list_raw(byte_format=byte_format, byte_data=byte_data)
    time_value = datetime.time(*unpacked_data)
    return time_value



field_type_to_serialize_function = {
    "Integer": serialize_integer,
    "IntegerList": serialize_integer_list,
    "Real": serialize_real,
    "RealList": serialize_real_list,
    "String": serialize_string,
    "StringList": serialize_string_list,
    "Binary": None,
    "Date": serialize_date,
    "Time": serialize_time,
    "DateTime": serialize_datetime,
    "Boolean": serialize_boolean,
}

field_type_to_deserialize_function = {
    "Integer": deserialize_integer,
    "IntegerList": deserialize_integer_list,
    "Real": deserialize_real,
    "RealList": deserialize_real_list,
    "String": deserialize_string,
    "StringList": deserialize_string_list,
    "Binary": None,
    "Date": deserialize_date,
    "Time": deserialize_time,
    "DateTime": deserialize_datetime,
    "Boolean": deserialize_boolean,
}

def serialize_feature_field(field_name, field_type, field_value):
    pass

def add_byte_len(byte_value, endianness="big"):
    byte_len = len(byte_value)
    byte_len_serialized = serialize_integer(int_value=byte_len, endianness=endianness)
    return b''.join([byte_len_serialized, byte_value])

def serialize_attributes(feature_attributes, geolayer_serialize_metadata=None, endianness="big"):
    serialized_field_list = [None] * len(feature_attributes)
    attributes_len = 0
    for i_field, (field_name, field_value) in enumerate(feature_attributes.items()):
        if geolayer_serialize_metadata is None:
            # serialize field name
            serialized_field_name = serialize_string(string_value=field_name)
            # serialize value
            serialized_field_value = serialize_string(string_value=str(field_value))
            serialized_field = b''.join([field_type_to_byte_code['String'], serialized_field_name, serialized_field_value])
            serialized_field = add_byte_len(byte_value=serialized_field, endianness=endianness)
        else:
            i_field = geolayer_metadata['fields'][field_name]['index']
            field_type = geolayer_metadata['fields'][field_name]['type']
            # print(i_field, field_name, field_type)
            # # serialize index  # TODO precompute index and type (serialize geolayer option)
            # serialize_integer(int=i_field)
            # # serialize type
            # serialize_type
            # # serialize value
            #

        serialized_field_list[i_field] = serialized_field
        attributes_len += len(serialized_field)

    # serialized_attributes_len = serialize_integer(int_value=attributes_len, endianness=endianness)
    # serialized_attributes = b''.join([serialized_attributes_len] + field_serialized)

    # add attributes len
    serialized_attributes = b''.join(serialized_field_list)
    serialized_attributes = add_byte_len(byte_value=serialized_attributes, endianness=endianness)

    return serialized_attributes

def deserialize_attributes_field(byte_data, endianness):

    next_byte_idx = 8
    field_name_type = bytes_code_to_field_type[byte_data[:next_byte_idx]]
    byte_idx = next_byte_idx
    next_byte_idx = next_byte_idx + 8

    if field_name_type == 'String':
        field_type = field_name_type
        field_name_len = int(byte_data[byte_idx:next_byte_idx], 16)
        next_byte_idx = next_byte_idx + field_name_len # TODO watch when update serialize/deserialize string will be update
        field_name = deserialize_string(byte_data=byte_data[byte_idx:next_byte_idx])
        byte_idx = next_byte_idx

        #len_string_field_name = deserialize_integer(byte_data=byte_data[byte_idx:next_byte_idx], endianness=endianness)
        #print(len_string_field_name)

        # elif field_name_type == 'Integer':
    else:
        raise ValueError('')

    field_value_function = field_type_to_deserialize_function[field_type]
    field_value = field_value_function(byte_data=byte_data[byte_idx:])

    # field_name_len = deserialize_integer(byte_data[:8], endianness=endianness)
    # print(field_name_len)
    return field_name, field_value

def deserialize_attributes(byte_data, endianness="big"):

    attributes_dict = {}
    byte_idx = 8
    deserialized_attributes_len = deserialize_integer(byte_data=byte_data[:byte_idx], endianness=endianness)
    next_byte_idx= byte_idx + 8
    # iterate over attributes field
    while byte_idx < deserialized_attributes_len:
        attributes_field_len = deserialize_integer(byte_data=byte_data[byte_idx:next_byte_idx], endianness=endianness)
        byte_idx=next_byte_idx
        next_byte_idx=byte_idx+attributes_field_len
        field_name, field_value = deserialize_attributes_field(byte_data=byte_data[byte_idx:next_byte_idx], endianness=endianness)
        attributes_dict[field_name] = field_value
        byte_idx = next_byte_idx
        next_byte_idx = next_byte_idx + 8

    return attributes_dict

if __name__ == "__main__":
    # Example usage
    int_list = [35643, 23456777654, 34322, -2, 0, -989, -76543234]
    endian = "big"  # or 'little
    # Example usage: datetime
    datetime_value = datetime.datetime(
        year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999
    )
    date_value = datetime_value.date()
    time_value = datetime_value.time()

    real_value = 35643.65356
    real_list = [
        35643.65356,
        23456777.654345676543,
        34322,
        -2,
        0,
        -989,
        -765432345.67876543,
    ]
    endianness = "big"  # Use "little" for little-endian

    string_list = [
        "hello",
        "foofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoobarbaz",
        "good bye",
    ]

    boolean_value = False

    # Example usage: real lit
    serialized_data = serialize_real(real_value, endianness)
    print(f"Serialized data: {serialized_data}")

    deserialized_list = deserialize_real(serialized_data, endianness)
    print(f"De-Serialized data: {deserialized_list}")

    # Example usage: real lit
    serialized_data = serialize_real_list(real_list, endianness)
    print(f"Serialized data: {serialized_data}")

    deserialized_list = deserialize_real_list(serialized_data, endianness)
    print(f"De-Serialized data: {deserialized_list}")

    # Serialize the integers list
    serialized_data = serialize_integer_list(int_list, endianness)
    print("Serialized integers:", serialized_data)

    # Deserialize the integers list
    deserialized_data = deserialize_integer_list(serialized_data, endianness)
    print("Deserialized integers:", deserialized_data)

    # Serialize the integer
    serialized_data = serialize_integer(int_list[0], endianness)
    print("Serialized integer:", serialized_data)

    # Deserialize the integer
    deserialized_data = deserialize_integer(serialized_data, endianness)
    print("Deserialized integer:", deserialized_data)

    serialized_data = serialize_string_list(string_list)
    print(f"Serialized string list: {serialized_data}")

    deserialized_list = deserialize_string_list(serialized_data)
    print(f"Deserialized string list: {deserialized_list}")

    serialized_data = serialize_string(string_list[0])
    print(f"Serialized string: {serialized_data}")

    deserialized_list = deserialize_string(serialized_data)
    print(f"Deserialized string: {deserialized_list}")

    serialized_data = serialize_boolean(boolean_value)
    print(f"Serialized boolean: {serialized_data}")

    deserialized_list = deserialize_boolean(serialized_data)
    print(f"Deserialized boolean: {deserialized_list}")

    byte_data = serialize_datetime(datetime_value, "big")
    print(f"Serialized datetime: {byte_data}")
    decoded_dt = deserialize_datetime(byte_data, "big")
    print(f"Deserialized datetime: {decoded_dt}")

    byte_data = serialize_date(date_value, "big")
    print(f"Serialized date: {byte_data}")
    decoded_dt = deserialize_date(byte_data, "big")
    print(f"Deserialized date: {decoded_dt}")

    byte_data = serialize_time(time_value, "big")
    print(f"Serialized time: {byte_data}")
    decoded_dt = deserialize_time(byte_data, "big")
    print(f"Deserialized time: {decoded_dt}")
    
    
    geolayer_metadata = geolayer_attributes_only_feature_clean["metadata"]

    for i_feat, feature in geolayer_attributes_only_feature_clean['features'].items():
        feature_attributes = feature.get('attributes')
        print(feature_attributes)
        feature_attributes_serialized = serialize_attributes(feature_attributes=feature_attributes)
        print(feature_attributes_serialized)
        print(feature_attributes_serialized.hex())
        deserialized_attributes = deserialize_attributes(byte_data=feature_attributes_serialized, endianness=endianness)
        print(deserialized_attributes)

# TODO
## - doit on garder la longueur de la chaine de character pour le données de type string ? OUI mais pas encoder tel quel (revoir les fonctions serialize et deserialize)
## - doit on ajouter la notion d'endianess pour les chaines de charactères ?