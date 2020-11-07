

def value_to_iterable_value(value, iterable_type=list):
    """
    Transform value to iterate value (list by default)
    :param value:
    :param iterable_type:
    :return:
    """
    if iterable_type not in {list, tuple, set}:
        raise Exception("iterable_type must be list, tuple or set")

    if value:
        if isinstance(value, iterable_type):
            new_value = value
        else:
            new_value = iterable_type([value])
    else:
        new_value = None

    return new_value