def format_date_to_str_value(datetime_value, format=['year', 'month', 'day']):
    """
    reformat to string value a datetime object you can choose an output pattern with format option parameter.

    :param datetime_value:
    :param format:
    :return:
    """

    if isinstance(format, str):
        format = [format]

    return_value = ''
    for v in format:
        if v == 'year':
            return_value += str(datetime_value.year)
        elif v == "month":
            return_value += str(datetime_value.month)
        elif v == "day":
            return_value += str(datetime_value.day)
        elif v == "hour":
            return_value += str(datetime_value.hour)
        elif v == "second":
            return_value += str(datetime_value.second)
        elif v == "microsecond":
            return_value += str(datetime_value.microsecond)
        else:
            raise Exception()

    return return_value
