import geoformat
from tests.test_all import test_function
from tests.data.geolayers import geolayer_attributes_only


geolayer_fields_type_scan_parameters = {
    0: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_integer',
        'try_to_force_type': False,
        'return_value': {'field_integer': {'list': False, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3,
                                           'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_type': False}}
    },
    1: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_integer_list',
        'try_to_force_type': False,
        'return_value': {'field_integer_list': {'list': True, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 4,
                                                'type_precision': 0, 'NoneValue': False, 'index': 0,
                                                'recast_type': False}}
    },
    2: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_real',
        'try_to_force_type': False,
        'return_value': {'field_real': {'list': False, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 7,
                                                'type_precision': 2, 'NoneValue': False, 'index': 0,
                                                'recast_type': False}}
    },
    3: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_real_list',
        'try_to_force_type': False,
        'return_value': {'field_real_list': {'list': True, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 10,
                                             'type_precision': 5, 'NoneValue': False, 'index': 0, 'recast_type': False}}
    },
    4: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_string',
        'try_to_force_type': False,
        'return_value': {'field_string': {'list': False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 5,
                                        'type_precision': 0, 'NoneValue': False, 'index': 0,
                                        'recast_type': False}}
    },
    5: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_string_list',
        'try_to_force_type': False,
        'return_value': {'field_string_list': {'list': True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8,
                                               'type_precision': 0, 'NoneValue': False, 'index': 0,
                                               'recast_type': False}}
    },
    6: {
        'geolayer': geolayer_attributes_only,
        'field_name': ['field_integer', 'field_string_list'],
        'try_to_force_type': False,
        'return_value': {'field_string_list': {'list': True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8,
                                               'type_precision': 0, 'NoneValue': False, 'index': 1,
                                               'recast_type': False},
                         'field_integer': {'list': False, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3,
                                           'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_type': False}
                         }
    },
}



# print(geoformat.geolayer_fields_type_scan(geolayer_attributes_only, field_name=['field_integer', 'field_string_list'], try_to_force_type=False))
# geolayer_fields_type_scan
print(test_function(geoformat.geolayer_fields_type_scan, geolayer_fields_type_scan_parameters))



