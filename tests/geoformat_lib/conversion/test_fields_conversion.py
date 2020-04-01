import datetime

import geoformat

from tests.test_all import test_function
from tests.data.geolayers import geolayer_attributes_only, geolayer_attributes_to_force_only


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
                                        'recast_type': False}},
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
        'field_name': 'field_date',
        'try_to_force_type': False,
        'return_value': {'field_date': {'list': False, 'type_field': {datetime.date}, 'type_int_bits': 0,
                                        'type_width': 10, 'type_precision': 0, 'NoneValue': False, 'index': 0,
                                        'recast_type': False}}
    },
    7: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_time',
        'try_to_force_type': False,
        'return_value': {'field_time': {'list': False, 'type_field': {datetime.time}, 'type_int_bits': 0,
                                        'type_width': 15, 'type_precision': 0, 'NoneValue': False, 'index': 0,
                                        'recast_type': False}}

    },
    8: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_datetime',
        'try_to_force_type': False,
        'return_value': {'field_datetime': {'list': False, 'type_field': {datetime.datetime}, 'type_int_bits': 0,
                                            'type_width': 26, 'type_precision': 0, 'NoneValue': False, 'index': 0,
                                            'recast_type': False}}
    },
    9: {
        'geolayer': geolayer_attributes_only,
        'field_name': 'field_binary',
        'try_to_force_type': False,
        'return_value': {'field_binary': {'list': False, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201,
                                          'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_type': False}}
    },
    10: {
        'geolayer': geolayer_attributes_only,
        'field_name': ['field_string_list', 'field_integer'],
        'try_to_force_type': False,
        'return_value': {'field_string_list': {'list': True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8,
                                               'type_precision': 0, 'NoneValue': False, 'index': 0,
                                               'recast_type': False},
                         'field_integer': {'list': False, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3,
                                           'type_precision': 0, 'NoneValue': False, 'index': 1, 'recast_type': False}
                         }
    },
    11: {
        'geolayer': geolayer_attributes_only,
        'field_name': None,
        'try_to_force_type': False,
        'return_value': {
            'field_integer': {'list': False, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3, 'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_type': False},
            'field_integer_list': {'list': True, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 4, 'type_precision': 0, 'NoneValue': False, 'index': 1, 'recast_type': False},
            'field_real': {'list': False, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 7, 'type_precision': 2, 'NoneValue': False, 'index': 2, 'recast_type': False},
            'field_real_list': {'list': True, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 10, 'type_precision': 5, 'NoneValue': False, 'index': 3, 'recast_type': False},
            'field_string': {'list': False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 5, 'type_precision': 0, 'NoneValue': False, 'index': 4, 'recast_type': False},
            'field_string_list': {'list': True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8, 'type_precision': 0, 'NoneValue': False, 'index': 5, 'recast_type': False},
            'field_date': {'list': False, 'type_field': {datetime.date}, 'type_int_bits': 0, 'type_width': 10, 'type_precision': 0, 'NoneValue': False, 'index': 6, 'recast_type': False},
            'field_time': {'list': False, 'type_field': {datetime.time}, 'type_int_bits': 0, 'type_width': 15, 'type_precision': 0, 'NoneValue': False, 'index': 7, 'recast_type': False},
            'field_datetime': {'list': False, 'type_field': {datetime.datetime}, 'type_int_bits': 0, 'type_width': 26, 'type_precision': 0, 'NoneValue': False, 'index': 8, 'recast_type': False},
            'field_binary': {'list': False, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201, 'type_precision': 0, 'NoneValue': False, 'index': 9, 'recast_type': False}}
    },
    12: {
        'geolayer': geolayer_attributes_to_force_only,
        'field_name': 'field_binary',
        'try_to_force_type': True,
        'return_value': {'field_binary': {'list': False, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201,
                                          'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_type': False}}
    }
}



print(geoformat.geolayer_fields_type_scan(geolayer_attributes_only, field_name="field_binary", try_to_force_type=True))

# geolayer_fields_type_scan
#print(test_function(geoformat.geolayer_fields_type_scan, geolayer_fields_type_scan_parameters))



