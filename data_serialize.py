import struct
import datetime
import base64
import timeit

field_type_to_bytes_code = {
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

field_type_to_bytes_type = {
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


def get_bytes_format(endianness, format_type):
    endian_format = ">" if endianness == "big" else "<"
    float_format = endian_format + format_type
    return float_format

def serialize_data(field_type, data, endianness):
    integer_bytes_format = get_bytes_format(endianness=endianness, format_type=field_type_to_bytes_type[field_type])
    int_list_byte = serialize_data_list_raw(bytes_format=integer_bytes_format, data_list=[data])
    return int_list_byte

def deserialize_data(field_type, bytes_data, endianness):
    integer_bytes_format = get_bytes_format(endianness=endianness, format_type=field_type_to_bytes_type[field_type])
    deserialized_data = deserialize_data_list_raw(format=integer_bytes_format, byte_data=bytes_data)[0]
    return deserialized_data


def serialize_data_list_with_nb_elem(field_type, data_list, endianness):
    # get the number of element in list
    len_list = len(data_list)
    integer_bytes_format = get_bytes_format(endianness=endianness, format_type=field_type_to_bytes_type["Integer"])


    # format the list element for struct
    format_typ_integer_list = field_type_to_bytes_type[field_type] * len_list
    integer_list_bytes_format = get_bytes_format(endianness=endianness, format_type=format_typ_integer_list)

    len_int_list_byte = serialize_data_list_raw(bytes_format=integer_bytes_format, data_list=[len_list])[:8]
    int_list_byte = serialize_data_list_raw(bytes_format=integer_list_bytes_format, data_list=data_list)
    return b''.join([len_int_list_byte, int_list_byte])

def deserialize_data_list_with_nb_elem(field_type, bytes_data, endianness):
    len_int_list = deserialize_integer2(data=bytes_data[:8], endianness=endianness)
    format_type = field_type_to_bytes_type[field_type] * len_int_list
    bytes_format = get_bytes_format(endianness=endianness, format_type=format_type)
    list_value = list(deserialize_data_list_raw(format=bytes_format, byte_data=bytes_data[8:]))

    return list_value

def serialize_data_list(bytes_format, data_list):
    bytes_data = b"".join([struct.pack(bytes_format, data) for data in data_list])
    return bytes_data

def serialize_data_list_raw(bytes_format, data_list):
    return struct.pack(bytes_format, *data_list)


def deserialize_data_list(format, byte_size, byte_data):
    num_data = len(byte_data) // byte_size
    data_list = [None] * num_data

    for i in range(num_data):
        start = i * byte_size
        end = (i + 1) * byte_size
        d = byte_data[start:end]
        data_list[i] = struct.unpack(format, d)[0]

    return data_list


def deserialize_data_list_raw(format, byte_data):
    return struct.unpack(format, byte_data)


def serialize_float(float_value, endianness="big"):
    # return serialize_float_list(float_list=[float_value], endianness=endianness)
    return serialize_data(field_type='Real', data=float_value, endianness=endianness)

def serialize_float_list(float_list, endianness="big"):
    return serialize_data_list_with_nb_elem(field_type='RealList', data_list=float_list, endianness=endianness)


def deserialize_float(bytes_data, endianness="big"):
    # return deserialize_float_list(bytes_data=bytes_data, endianness=endianness)[0]
    return deserialize_data(field_type='Real', bytes_data=bytes_data, endianness=endianness)

def deserialize_float_list(bytes_data, endianness="big"):
    return deserialize_data_list_with_nb_elem(field_type='RealList', bytes_data=bytes_data, endianness=endianness)
    # bytes_format = get_bytes_format(endianness=endianness, format_type="d")
    # return deserialize_data_list(format=bytes_format, byte_size=8, byte_data=bytes_data)


def serialize_integer(int, endianness="big"):
    return serialize_integer_list(int_list=[int], endianness=endianness)

def serialize_integer2(int, endianness="big"):
    # return serialize_integer_list2(int_list=[int], endianness=endianness)[8:]
    return serialize_data(field_type='Integer', data=int, endianness=endianness)



def serialize_integer_list(int_list, endianness="big"):
    bytes_format = get_bytes_format(endianness=endianness, format_type="q")
    return serialize_data_list(bytes_format=bytes_format, data_list=int_list)

def serialize_integer_list2(int_list, endianness="big"):
    return serialize_data_list_with_nb_elem(field_type='IntegerList', data_list=int_list, endianness=endianness)

def deserialize_integer(data, endianness="big", byte_size=8):
    return deserialize_integer_list(
        data=data, endianness=endianness, byte_size=byte_size
    )[0]


def deserialize_integer2(data, endianness="big"):
    # format_type = field_type_to_bytes_type['Integer']
    # bytes_format = get_bytes_format(endianness=endianness, format_type=format_type)
    # return deserialize_data_list_raw(format=bytes_format, byte_data=data)[0]
    return deserialize_data(field_type='Integer', bytes_data=data, endianness=endianness)


def deserialize_integer_list(data, endianness="big", byte_size=8):
    bytes_format = get_bytes_format(endianness=endianness, format_type="q")
    return deserialize_data_list(
        format=bytes_format, byte_size=byte_size, byte_data=data
    )

def deserialize_integer_list2(bytes_data, endianness="big"):
    len_int_list = deserialize_integer2(data=bytes_data[:8], endianness=endianness)
    format_type = field_type_to_bytes_type['IntegerList'] * len_int_list
    bytes_format = get_bytes_format(endianness=endianness, format_type=format_type)
    return list(deserialize_data_list_raw(format=bytes_format, byte_data=bytes_data[8:]))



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
    bytes_format = get_bytes_format(endianness="big", format_type="?")
    return serialize_data_list_raw(bytes_format=bytes_format, data_list=[boolean_value])


def deserialize_boolean(bytes_data):
    bytes_format = get_bytes_format(endianness="big", format_type="?")
    return deserialize_data_list_raw(
        format=bytes_format,
        byte_data=bytes_data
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

    bytes_format = get_bytes_format(endianness=endianness, format_type=format_type)
    serialize_datetime = serialize_data_list_raw(
        bytes_format=bytes_format, data_list=data_list
    )
    return serialize_datetime


def deserialize_datetime(byte_data, endianness="big"):
    bytes_format = get_bytes_format(endianness=endianness, format_type="HBBBBBH")
    unpacked_data = deserialize_data_list_raw(format=bytes_format, byte_data=byte_data)
    dt = datetime.datetime(*unpacked_data)
    return dt


def serialize_date(date_value, endianness="big"):
    return serialize_datetime(datetime_value=date_value, endianness=endianness)


def deserialize_date(bytes_data, endianness="big"):
    bytes_format = get_bytes_format(endianness=endianness, format_type="HBB")
    unpacked_data = deserialize_data_list_raw(format=bytes_format, byte_data=bytes_data)
    date_value = datetime.date(*unpacked_data)
    return date_value


def serialize_time(time_value, endianness="big"):
    return serialize_datetime(datetime_value=time_value, endianness=endianness)


def deserialize_time(bytes_data, endianness="big"):
    bytes_format = get_bytes_format(endianness=endianness, format_type="BBBH")
    unpacked_data = deserialize_data_list_raw(format=bytes_format, byte_data=bytes_data)
    time_value = datetime.time(*unpacked_data)
    return time_value

def compare_perf(type, data_list):
    setup_code = f"from __main__ import serialize_{type}_list, serialize_{type}_list2, deserialize_{type}_list, deserialize_{type}_list2, {data_list}, serialized_data_1, serialized_data_2, endianness"
    tim1 =timeit.timeit(f"serialize_{type}_list({data_list}, endianness)", setup=setup_code, number=100000)
    tim2 = timeit.timeit(f"serialize_{type}_list2({data_list}, endianness)", setup=setup_code, number=100000)
    tim3 =timeit.timeit(f"deserialize_{type}_list(serialized_data_1, endianness)", setup=setup_code, number=100000)
    tim4 = timeit.timeit(f"deserialize_{type}_list2(serialized_data_2, endianness)", setup=setup_code, number=100000)
    tim5 = timeit.timeit(f"deserialize_{type}_list(serialize_{type}_list({data_list}, endianness), endianness)", setup=setup_code, number=100000)
    tim6 = timeit.timeit(f"deserialize_{type}_list2(serialize_{type}_list2({data_list}, endianness), endianness)", setup=setup_code, number=100000)

    print(f"serialize v1  : {tim1:.6f} secondes")
    print(f"serialize v2  : {tim2:.6f} secondes")
    print()
    print(f"deserialize v1  : {tim3:.6f} secondes")
    print(f"deserialize v2 : {tim4:.6f} secondes")
    print()
    print(f"full serialize deserialize v1  : {tim5:.6f} secondes")
    print(f"full serialize deserialize v2  : {tim6:.6f} secondes")

    tim1 =timeit.timeit(f"serialize_{type}_list({data_list}*1000, endianness)", setup=setup_code, number=100000)
    tim2 = timeit.timeit(f"serialize_{type}_list2({data_list}*1000, endianness)", setup=setup_code, number=100000)
    tim3 =timeit.timeit(f"deserialize_{type}_list(serialized_data_1, endianness)", setup=setup_code, number=100000)
    tim4 = timeit.timeit(f"deserialize_{type}_list2(serialized_data_2, endianness)", setup=setup_code, number=100000)
    tim5 = timeit.timeit(f"deserialize_{type}_list(serialize_{type}_list({data_list}*1000, endianness), endianness)", setup=setup_code, number=100000)
    tim6 = timeit.timeit(f"deserialize_{type}_list2(serialize_{type}_list2({data_list}*1000, endianness), endianness)", setup=setup_code, number=100000)
    print(f"serialize v1  * 1000: {tim1:.6f} secondes")
    print(f"serialize v2  * 1000: {tim2:.6f} secondes")
    print()
    print(f"deserialize v1  * 1000: {tim3:.6f} secondes")
    print(f"deserialize v2 * 1000: {tim4:.6f} secondes")
    print()
    print(f"full serialize deserialize v1  * 1000: {tim5:.6f} secondes")
    print(f"full serialize deserialize v2  * 1000: {tim6:.6f} secondes")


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

    # serialized_data = serialize_string_list(string_list)
    # print(f"Serialized string list raw: {serialized_data}")
    # print(
    #     f"Serialized string list base64: {base64.b64encode(serialized_data).decode('utf-8')}"
    # )
    # print(f"Serialized string list hex: {serialized_data.hex()}")
    # Serialize the integers list
    serialized_data_1 = serialize_integer_list(int_list, endianness)
    print("Serialized integers v1:", serialized_data)
    serialized_data_2 = serialize_integer_list2(int_list, endianness)
    print("Serialized integers v2:", serialized_data)

    deserialized_data = deserialize_integer_list(serialized_data_1, endianness)
    print("Deserialized integers v1:", deserialized_data)
    deserialized_data = deserialize_integer_list2(serialized_data_2, endianness)
    print("Deserialized integers V2:", deserialized_data)

    compare_perf(type='integer', data_list='int_list')
