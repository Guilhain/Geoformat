import struct
import datetime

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
    float_format = endian_format + format_type
    return float_format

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
    len_int_list = deserialize_integer(data=byte_data[:8], endianness=endianness)
    format_type = field_type_to_byte_type[field_type] * len_int_list
    byte_format = get_byte_format(endianness=endianness, format_type=format_type)
    list_value = list(deserialize_data_list_raw(byte_format=byte_format, byte_data=byte_data[8:]))

    return list_value

def serialize_data_list_raw(byte_format, data_list):
    return struct.pack(byte_format, *data_list)

def deserialize_data_list_raw(byte_format, byte_data):
    return struct.unpack(byte_format, byte_data)

def serialize_float(float_value, endianness="big"):
    return serialize_data(field_type='Real', data=float_value, endianness=endianness)

def serialize_float_list(float_list, endianness="big"):
    return serialize_data_list_with_nb_elem(field_type='RealList', data_list=float_list, endianness=endianness)

def deserialize_float(byte_data, endianness="big"):
    return deserialize_data(field_type='Real', byte_data=byte_data, endianness=endianness)

def deserialize_float_list(byte_data, endianness="big"):
    return deserialize_data_list_with_nb_elem(field_type='RealList', byte_data=byte_data, endianness=endianness)

def serialize_integer(int, endianness="big"):
    return serialize_data(field_type='Integer', data=int, endianness=endianness)

def serialize_integer_list(int_list, endianness="big"):
    return serialize_data_list_with_nb_elem(field_type='IntegerList', data_list=int_list, endianness=endianness)

def deserialize_integer(data, endianness="big"):
    return deserialize_data(field_type='Integer', byte_data=data, endianness=endianness)

def deserialize_integer_list(byte_data, endianness="big"):
    return deserialize_data_list_with_nb_elem(field_type='IntegerList', byte_data=byte_data, endianness=endianness)

def serialize_string(string):
    string_data = f"{len(string):08x}{string}"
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

    float_value = 35643.65356
    float_list = [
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

    # Example usage: float lit
    serialized_data = serialize_float(float_value, endianness)
    print(f"Serialized data: {serialized_data}")

    deserialized_list = deserialize_float(serialized_data, endianness)
    print(f"De-Serialized data: {deserialized_list}")

    # Example usage: float lit
    serialized_data = serialize_float_list(float_list, endianness)
    print(f"Serialized data: {serialized_data}")

    deserialized_list = deserialize_float_list(serialized_data, endianness)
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


# TODO
## - doit on garder la longueur de la chaine de character pour le données de type string ?
