import struct
import datetime

def get_bytes_format(endianness, format_type):
    endian_format = ">" if endianness == "big" else "<"
    float_format = endian_format + format_type
    return float_format

def serialize_data_list(bytes_format, data_list):
    bytes_data = b"".join([struct.pack(bytes_format, data) for data in data_list])
    return bytes_data


def deserialize_data_list(format, byte_size, data):
    num_data = len(data) // byte_size
    data_list = [None] * num_data

    for i in range(num_data):
        start = i * byte_size
        end = (i + 1) * byte_size
        d = data[start:end]
        data_list[i] = struct.unpack(format, d)[0]

    return data_list

def serialize_float(float_value, endianness="big"):
    return serialize_float_list(float_list=[float_value], endianness=endianness)

def serialize_float_list(float_list, endianness="big"):
    bytes_format = get_bytes_format(endianness=endianness, format_type='d')
    return serialize_data_list(bytes_format=bytes_format, data_list=float_list)

def deserialize_float(bytes_data, endianness="big"):
    return deserialize_float_list(bytes_data=bytes_data, endianness=endianness)[0]

def deserialize_float_list(bytes_data, endianness="big"):
    bytes_format = get_bytes_format(endianness=endianness, format_type='d')
    return deserialize_data_list(format=bytes_format, byte_size=8, data=bytes_data)

def serialize_integer(int, endianness="big"):
    return serialize_integer_list(int_list=[int], endianness=endianness)

def serialize_integer_list(int_list, endianness="big"):
    bytes_format = get_bytes_format(endianness=endianness, format_type='q')
    return serialize_data_list(bytes_format=bytes_format, data_list=int_list)


def deserialize_integer(data, endianness='big', byte_size=8):
    return deserialize_integer_list(data=data, endianness=endianness, byte_size=byte_size)[0]

def deserialize_integer_list(data, endianness='big', byte_size=8):
    bytes_format = get_bytes_format(endianness=endianness, format_type='q')
    return deserialize_data_list(format=bytes_format, byte_size=byte_size, data=data)


def serialize_string(string):
    string_data = f"{len(string):08x}{string}"
    return string_data.encode("utf-8")

def serialize_string_list(string_list):
    string_data = f"{len(string_list):08x}" + ''.join([f"{len(s):08x}{s}" for s in string_list])
    byte_data = string_data.encode('utf-8')
    return byte_data

def deserialize_string(byte_data):
    return byte_data[8:].decode('utf8')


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

def serialize_datetime(dt, endian='big'):
    year, month, day, hour, minute, second, microsecond = dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second, dt.microsecond
    format_str = '>' if endian == 'big' else '<'
    format_str += 'HBBBBB'
    packed_data = struct.pack(format_str, year, month, day, hour, minute, second)
    return packed_data

def deserialize_datetime(byte_data, endian='big'):
    format_str = '>' if endian == 'big' else '<'
    format_str += 'HBBBBB'
    unpacked_data = struct.unpack(format_str, byte_data)
    year, month, day, hour, minute, second = unpacked_data
    dt = datetime.datetime(year, month, day, hour, minute, second)
    return dt
def float_to_bytes(value):
    packed_value = struct.pack("f", value)
    return packed_value

def bytes_to_float(byte_data):
    value = struct.unpack("f", byte_data)[0]
    return value

def serialize_boolean(boolean_value):
    bytes_format = get_bytes_format(endianness='big', format_type='?')
    return serialize_data_list(bytes_format=bytes_format, data_list=[boolean_value])

def deserialize_boolean(bytes_data):
    bytes_format = get_bytes_format(endianness='big', format_type='?')
    return deserialize_data_list(format=bytes_format, byte_size=1, data=bytes_data)[0]

if __name__ == '__main__':

    # Example : integer list
    print(23456777654345676543 > 9223372036854775807)
    print(type(23456777654345676543))
    # Example usage
    int_list = [35643, 23456777654, 34322, -2, 0, -989, -76543234]
    endian = 'big'  # or 'little
    # Example usage: datetime
    dt = datetime.datetime(2023, 3, 15)
    byte_data = serialize_datetime(dt, 'big')
    print(byte_data)
    decoded_dt = deserialize_datetime(byte_data, 'big')
    print(decoded_dt)
    float_value = 35643.65356
    float_list = [35643.65356, 23456777.654345676543, 34322, -2, 0, -989, -765432345.67876543]
    endianness = "big"  # Use "little" for little-endian

    string_list = ["hello",
                   "foofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoofoobarbaz",
                   "good bye"]

    boolean_value = True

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




