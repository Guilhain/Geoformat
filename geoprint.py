def print_line(field_name_list, max_len_value_list, separator='|'):
    """ Data printing

    :param field_name_list:
    :param max_len_value_list:
    :param separator:
    :return:
    """
    line = separator \
           + separator.join([(' ' * (len_value + 2))[:1]
                             + str(field_name_list[i_field])
                             + (' ' * (len_value + 2))[len(str(field_name_list[i_field]))+1:]
                             for i_field, len_value in enumerate(max_len_value_list)]) \
           + separator

    return line


def print_header_separator(max_len_value_list, table_type='RST'):
    """

    :param max_len_value_list:
    :param table_type:
    :return:
    """
    if table_type == 'RST':
        separator = '+'
        header = '='
    elif table_type == 'MD':
        separator = '|'
        header = '-'
    else:
        raise ValueError('Error table type value {} not valid')

    combi = header + separator + header

    return separator \
           + header \
           + combi.join([header * len_value for len_value in max_len_value_list]) \
           + header \
           + separator


def print_line_separator(max_len_value_list):
    """

    :param max_len_value_list:
    :return:
    """
    return '+-' \
           + '-+-'.join(['-' * len_value for len_value in max_len_value_list]) \
           + '-+'


def print_features_data_table(geolayer,
                              field_name_list=None,
                              print_i_feat=True,
                              table_type='RST',
                              light=True,
                              display_geo_data=False,
                              max_len_coordinates=30):
    """

    :param geolayer:
    :param field_name_list:
    :param print_i_feat:
    :param table_type:
    :param light:
    :param display_geo_data:
    :param max_len_coordinates:
    :return:
    """
    if not field_name_list:
        # create field name
        field_name_list = [None] * len(geolayer['metadata']['fields'])
        for i_field, field_name in enumerate(geolayer['metadata']['fields']):
            idx_field = geolayer['metadata']['fields'][field_name]['index']
            field_name_list[idx_field] = field_name

    max_len_value_list = [len(field_name) for field_name in field_name_list]

    if print_i_feat:
        key_max_len = len('i_feat')

    if display_geo_data:
        max_len_value_list += [len('type'), len('coordinates')]

    for i_feat in geolayer['features']:
        len_value_list = [len(str(geolayer['features'][i_feat]['attributes'][field_name])) if field_name in geolayer['features'][i_feat]['attributes'] else 0 for field_name in
                          field_name_list]

        if display_geo_data:
            len_coordinates = len(str(geolayer['features'][i_feat]['geometry']['coordinates']))
            if max_len_coordinates:
                if len_coordinates > max_len_coordinates:
                    len_coordinates = max_len_coordinates

            len_value_list += [len(str(geolayer['features'][i_feat]['geometry']['type'])), len_coordinates]

        # compute len data_value
        for i_len_value, len_value in enumerate(len_value_list):
            if len_value > max_len_value_list[i_len_value]:
                max_len_value_list[i_len_value] = len_value

            # compute key len
            if print_i_feat:
                if len(str(i_feat)) > key_max_len:
                    key_max_len = len(str(i_feat))

    if print_i_feat:
        # add key_field_name to field_name_list
        max_len_value_list = [key_max_len] + max_len_value_list
        # add max key len to key len value list
        complete_field_name_list = ['i_feat'] + field_name_list
    else:
        complete_field_name_list = field_name_list

    # add field type and coordinates at the end
    if display_geo_data:
        complete_field_name_list = complete_field_name_list + ['type', 'coordinates']

    if table_type == 'RST':
        yield print_line_separator(max_len_value_list)

    yield print_line(complete_field_name_list, max_len_value_list)
    yield print_header_separator(max_len_value_list, table_type=table_type)

    for i_feat in geolayer['features']:

        field_value_list = [geolayer['features'][i_feat]['attributes'][field_name] if field_name in geolayer['features'][i_feat]['attributes'] else None for field_name in field_name_list]

        if print_i_feat:
            field_value_list = [i_feat] + field_value_list

        if display_geo_data:
            geometry_type = geolayer['features'][i_feat]['geometry']['type']
            field_value_list += [geometry_type]

            if geometry_type == 'GeometryCollection':
                coordinates_value = str(geolayer['features'][i_feat]['geometry']['geometries'])
            else:
                coordinates_value = str(geolayer['features'][i_feat]['geometry']['coordinates'])

            if max_len_coordinates:
                coordinates_value = coordinates_value[:max_len_coordinates]

                if len(coordinates_value) == max_len_coordinates:
                    if geometry_type.upper() in ['POINT', 'GEOMETRYCOLLECTION']:  # ['Point', 'GeometryCollection']
                        coordinates_value = coordinates_value[:-5] + ' ...]'
                    elif geometry_type.upper() in ['LINESTRING', 'MULTIPOINT']:  # ['LineString', 'MultiPoint']
                        coordinates_value = coordinates_value[:-6] + ' ...]]'
                    elif geometry_type.upper() in ['POLYGON', 'MULTILINESTRING']:  # ['Polygon', 'MultiLineString']
                        coordinates_value = coordinates_value[:-7] + ' ...]]]'
                    elif geometry_type.upper() in ['MULTIPOLYGON']:  # ['MultiPolygon']
                        coordinates_value = coordinates_value[:-8] + ' ...]]]]'

            field_value_list += [coordinates_value]

        yield print_line(field_value_list, max_len_value_list)

        if table_type == 'RST':
            if light is False:
                yield print_line_separator(max_len_value_list)

    if table_type == 'RST':
        yield print_line_separator(max_len_value_list)


def print_metadata_field_table(geolayer,
                               field_name_list=None,
                               key_field_name='name',
                               order_value=True,
                               table_type='RST',
                               light=True):
    """
    Return a generator

    :param geolayer:
    :param field_name_list:
    :param key_field_name:
    :param order_value:
    :param table_type:
    :param light:
    :return:
    """

    dict_data = geolayer['metadata']['fields']
    if not field_name_list:
        # field_name_list = dict_data.items()[0][1].keys()
        key_0 = list(dict_data.keys())[0]
        field_name_list = list(dict_data[key_0].keys())

    max_len_value_list = [len(str(field_name)) for field_name in field_name_list]

    # create a calling list who is
    call_feature_order = list(dict_data.keys())

    # compute max len for data_value
    key_max_len = 0
    for i_field, key in enumerate(dict_data):
        len_value_list = [len(str(dict_data[key][field_name])) for field_name in field_name_list]
        # compute len data_value
        for i_len_value, len_value in enumerate(len_value_list):
            if len_value > max_len_value_list[i_len_value]:
                max_len_value_list[i_len_value] = len_value
        # compute key len
        if len(str(key)) > key_max_len:
            key_max_len = len(str(key))

        if order_value:
            idx = dict_data[key]['index']
            call_feature_order[idx] = key

    # add max key len to key len value list
    max_len_value_list = [key_max_len] + max_len_value_list

    # add key_field_name to field_name_list
    complete_field_name_list = [key_field_name] + field_name_list

    # create line separator
    line_separator = print_line_separator(max_len_value_list)

    # create fields name line
    line_field_name = print_line(complete_field_name_list, max_len_value_list)

    # generate table to print
    if table_type == 'RST':
        yield line_separator
    yield line_field_name
    yield print_header_separator(max_len_value_list, table_type=table_type)

    # for i_field, key in enumerate(dict_data):
    for i_feat in call_feature_order:
        field_value_list = [i_feat] + [dict_data[i_feat][field_name] for field_name in field_name_list]
        yield print_line(field_value_list, max_len_value_list)
        if not light:
            yield line_separator

    if table_type == 'RST':
        yield print_line_separator(max_len_value_list)
