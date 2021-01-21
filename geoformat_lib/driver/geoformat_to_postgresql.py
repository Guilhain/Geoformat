from geoformat_lib.conf.fields_variable import geoformat_field_type_to_postgresql_type


def fields_metadata_to_create_table_fields_structure(fields_metadata):

    field_structure_list = [None] * len(fields_metadata)
    for i_field, (field_name, field_metadata) in enumerate(fields_metadata.items()):
        field_type = field_metadata['type']
        print(field_type)
        field_type_pg = geoformat_field_type_to_postgresql_type[field_type]
        field_structure = '{field_name} {field_type_pg}'.format(field_name=field_name, field_type_pg=field_type_pg)
        field_index = field_metadata.get('index', i_field)
        field_structure_list[field_index] = field_structure

    table_fields_structure = ', '.join(field_structure_list)

    return table_fields_structure


def geometry_ref_to_geometry_field_structure(geometry_ref, geometry_field_name):

    return '{geometry_field_name} geometry'


def geolayer_to_db(
        geolayer,
        host,
        database_name,
        user,
        password,
        port=5432,
        schema='public',
        geometry_column_name='geom',
        overwrite=True
):

    # connect to database
    conn_string = "host={host} user={user} dbname={dbname} password={password} port={port}".format(
        host=host,
        user=user,
        password=password,
        dbname=database_name,
        port=port)
    database_connection = psycopg2.connect(conn_string)
    cursor = database_connection.cursor()

    # get table name
    table_name = geolayer['metadata']['name']

    # if overwrite
    if overwrite:
        overwrite_request = """
        DROP TABLE IF EXISTS {schema}.{table_name};
        """.format(schema=schema, table_name=table_name)
        print(overwrite_request)
        cursor.execute(overwrite_request)
        database_connection.commit()

    # get attributes field table structure
    geolayer_fields_metadata = geolayer['metadata'].get('fields', None)
    table_fields_structure = ''
    if geolayer_fields_metadata:
        table_fields_structure = fields_metadata_to_create_table_fields_structure(geolayer_fields_metadata)

    # add geometry field
    geolayer_geometry_metadata = geolayer['metadata'].get('geometry_ref', None)
    if geolayer_geometry_metadata:
        if table_fields_structure:
            table_fields_structure += ', '
        table_fields_structure += geometry_ref_to_geometry_field_structure(geolayer_geometry_metadata, geometry_column_name)

    create_table_request = """
    CREATE TABLE {schema}.{table_name} ({table_fields_structure});
    """.format(schema=schema, table_name=table_name, table_fields_structure=table_fields_structure)
    print(create_table_request)
    # cursor.execute(create_table_request)
    # database_connection.commit()

