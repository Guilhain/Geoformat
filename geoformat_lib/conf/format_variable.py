

def value_to_iterable_value(value, iterable_type=list):
    """
    Transform value to iterate value (list by default)

    :param value: value that we want to transfomr
    :param iterable_type: iterable type to transform
    :return: input value transform to given (by iterable_type) iterable value type
    """

    # check if iterable type if iterable
    if iterable_type not in {list, tuple, set}:
        raise Exception("iterable_type must be list, tuple or set")

    # make type transform
    if value:
        # if output type is same that input
        if isinstance(value, iterable_type):
            new_value = value
        else:
            # if input type is yet iterable
            if isinstance(value, (list, tuple, set)):
                value = list(value)
            else:
                # if not make it iterable
                value = [value]
            # transform input type
            new_value = iterable_type(value)
    else:
        new_value = None

    return new_value
