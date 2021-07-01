from tests.data.geolayers import (
    geolayer_attributes_only,
    geolayer_attributes_only_boolean_false,
    geolayer_geometry_only_all_geometries_type,
    geolayer_fr_dept_data_and_geometry,
    geolayer_attributes_to_force_only_forced
)

from tests.data.fields_metadata import (
    geolayer_attributes_only_fields_metadata,
    geolayer_attributes_only_fields_metadata_without_index,
    geolayer_data_fields_metadata_complete,
    geolayer_data_fields_metadata_extract,
)


from geoformat_lib.driver.postgresql_driver import (
    fields_metadata_to_create_table_fields_structure,
    geolayer_to_postgres,
    geometry_ref_to_geometry_field_structure
)

from tests.test_all import test_function

try:
    import psycopg2
    import psycopg2.extras
    import_psycopg2_success = True
except ImportError:
    import_psycopg2_success = False


host = "localhost"
database_name = "guilhain"
user = "redpig"
password = "Flostib4"
port = 5433
schema = "public"
geometry_column_name = "geom"
overwrite = True

fields_metadata_to_create_table_fields_structure_parameters = {
    0: {
        "geolayer_fields_metadata": geolayer_attributes_only_fields_metadata,
        "consider_width_and_precision": False,
        "return_value": "field_integer integer, field_integer_list integer[], field_real numeric, field_real_list numeric[], field_string character varying, field_string_list character varying[], field_date date, field_time time, field_datetime timestamp, field_binary bytea, field_boolean boolean"
    },
    1: {
        "geolayer_fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "consider_width_and_precision": False,
        "return_value": "field_integer integer, field_integer_list integer[], field_real numeric, field_real_list numeric[], field_string character varying, field_string_list character varying[], field_date date, field_time time, field_datetime timestamp, field_binary bytea, field_boolean boolean"

    },
    2: {
        "geolayer_fields_metadata": geolayer_data_fields_metadata_complete,
        "consider_width_and_precision": False,
        "return_value": "CODE_DEPT character varying, NOM_DEPT character varying"
    },
    3: {
        "geolayer_fields_metadata": geolayer_data_fields_metadata_extract,
        "consider_width_and_precision": False,
        "return_value": "CODE_DEPT character varying, NOM_DEPT character varying"
    },
    4: {
        "geolayer_fields_metadata": geolayer_attributes_only_fields_metadata,
        "consider_width_and_precision": True,
        "return_value": "field_integer integer, field_integer_list integer[], field_real numeric(9, 5), field_real_list numeric[], field_string character varying(5), field_string_list character varying[], field_date date, field_time time, field_datetime timestamp, field_binary bytea, field_boolean boolean"
    },
    5: {
        "geolayer_fields_metadata": geolayer_attributes_only_fields_metadata_without_index,
        "consider_width_and_precision": True,
        "return_value": "field_integer integer, field_integer_list integer[], field_real numeric(9, 5), field_real_list numeric[], field_string character varying(5), field_string_list character varying[], field_date date, field_time time, field_datetime timestamp, field_binary bytea, field_boolean boolean"
    },
    6: {
        "geolayer_fields_metadata": geolayer_data_fields_metadata_complete,
        "consider_width_and_precision": True,
        "return_value": "CODE_DEPT character varying(2), NOM_DEPT character varying(23)"
    },
    7: {
        "geolayer_fields_metadata": geolayer_data_fields_metadata_extract,
        "consider_width_and_precision": True,
        "return_value": "CODE_DEPT character varying(2), NOM_DEPT character varying(10)"
    },
}

geolayer_to_postgres_parameters = {
    0: {
        "geolayer": geolayer_attributes_only,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": False,
        "consider_width_and_precision": True,
        "return_value": None
    },
    1: {
        "geolayer": geolayer_geometry_only_all_geometries_type,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": 'Polygon',
        "consider_width_and_precision": True,
        "return_value": None
    },
    2: {
        "geolayer":geolayer_fr_dept_data_and_geometry,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": False,
        "consider_width_and_precision": True,
        "return_value": None
    },
    3: {
        "geolayer": geolayer_attributes_to_force_only_forced,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": False,
        "consider_width_and_precision": True,
        "return_value": None
    },
    4: {
        "geolayer": geolayer_attributes_only_boolean_false,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": False,
        "consider_width_and_precision": True,
        "return_value": None
    }
}

geometry_ref_to_geometry_field_structure_parameters = {
    0: {
        "geometry_ref": {
            "type": {
                "Point",
                "LineString",
                "Polygon",
                "MultiPoint",
                "MultiLineString",
                "MultiPolygon",
                "GeometryCollection",
            },
            "crs": 4326,
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": False,
        "srid": None,
        "return_value": "geom geometry('Geometry')"
    },
    1: {
        "geometry_ref": {
            "type": {"Point"}
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": False,
        "srid": None,
        "return_value": "geom geometry('Geometry')"
    },
    2: {
        "geometry_ref": {
            "type": {"Point"}
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": True,
        "srid": None,
        "return_value": "geom geometry('Point')"
    },
    3: {
        "geometry_ref": {
            "type": {"Point"}
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": True,
        "srid": 4326,
        "return_value": "geom geometry('Point', 4326)"
    },
    4: {
        "geometry_ref": {
            "type": {"Point", "LineString"}
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": True,
        "srid": None,
        "return_value": "geom geometry('Geometry')"
    },
    5: {
        "geometry_ref": {
            "type": {"Point", "LineString"}
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": True,
        "srid": 4326,
        "return_value": "geom geometry('Geometry', 4326)"
    }
}


def test_all():

    if import_psycopg2_success is True:
        # fields_metadata_to_create_table_fields_structure_parameters
        print(test_function(fields_metadata_to_create_table_fields_structure, fields_metadata_to_create_table_fields_structure_parameters))

        # geolayer_to_postgres_parameters
        print(test_function(geolayer_to_postgres, geolayer_to_postgres_parameters))

        # geometry_ref_to_geometry_field_structure
        print(test_function(geometry_ref_to_geometry_field_structure, geometry_ref_to_geometry_field_structure_parameters))


if __name__ == '__main__':
    test_all()
