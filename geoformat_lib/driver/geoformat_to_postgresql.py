from geoformat_lib.conf.fields_variable import geoformat_field_type_to_postgresql_type
from geoformat_lib.conversion.geometry_conversion import geometry_to_wkb

import psycopg2


def fields_metadata_to_create_table_fields_structure(fields_metadata):
    field_structure_list = [None] * len(fields_metadata)
    for i_field, (field_name, field_metadata) in enumerate(fields_metadata.items()):
        field_type = field_metadata['type']
        field_type_pg = geoformat_field_type_to_postgresql_type[field_type]
        field_structure = '{field_name} {field_type_pg}'.format(field_name=field_name, field_type_pg=field_type_pg)
        field_index = field_metadata.get('index', i_field)
        field_structure_list[field_index] = field_structure

    table_fields_structure = ', '.join(field_structure_list)

    return table_fields_structure


def geometry_ref_to_geometry_field_structure(geometry_field_name):
    return '{geometry_field_name} geometry'.format(geometry_field_name=geometry_field_name)


def format_values(geolayer):

    fields_metadata = geolayer['metadata']['fields']
    nb_features = len(geolayer['features'])
    nb_fields = len(geolayer['metadata']['fields'])

    geometry_field = False
    if 'geometry_ref' in geolayer['metadata']:
        geometry_field = True

    if geometry_field:
        nb_fields += 1

    field_structure_list = [None] * len(fields_metadata)
    for i_field, (field_name, field_metadata) in enumerate(fields_metadata.items()):
        field_index = field_metadata.get('index', i_field)
        field_structure_list[field_index] = field_name

    values = [None] * nb_features
    for ii, (i_feat, feature) in enumerate(geolayer['features'].items()):

        feature_attributes = feature['attributes']
        feature_values_format = [None] * nb_fields
        for i_field, fields_name in enumerate(field_structure_list):
            feature_values_format[i_field] = feature_attributes[fields_name]

        if 'geometry' in feature:
            feature_geometry = feature['geometry']
            feature_geometry_wkb = geometry_to_wkb(feature_geometry)
            feature_values_format[-1] = feature_geometry_wkb

        values[ii] = feature_values_format

    return values


def method_execute_batch(connection, cursor, schema, table_name, values):
    nb_fields = len(values[0])
    field_struct = ', '.join(['%s'] * nb_fields)
    insert_into_request = "INSERT INTO {schema}.{table} VALUES ({field_struct})"
    psycopg2.extras.execute_batch(
        cursor,
        insert_into_request.format(
            schema=schema,
            table=table_name,
            field_struct=field_struct
            ),
        values
    )
    connection.commit()


def geolayer_to_postgres(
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
        table_fields_structure += geometry_ref_to_geometry_field_structure(geometry_column_name)

    # create table
    create_table_request = """
    CREATE TABLE {schema}.{table_name} ({table_fields_structure});
    """.format(schema=schema, table_name=table_name, table_fields_structure=table_fields_structure)
    cursor.execute(create_table_request)
    database_connection.commit()

    # insert into with batch execute
    values = format_values(geolayer)
    method_execute_batch(connection=database_connection, cursor=cursor, schema=schema, table_name=table_name, values=values)

