import datetime

import geoformat

from tests.test_all import test_function
from tests.data.geolayers import geolayer_attributes_only, geolayer_attributes_to_force_only


geolayer_fields_type_scan_parameters = {
    # 0: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_integer',
    #     'try_to_force_type': False,
    #     'return_value': {'field_integer': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3,
    #                                        'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                        'native_type': {int}}},
    # },
    # 1: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_integer_list',
    #     'try_to_force_type': False,
    #     'return_value': {'field_integer_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 4,
    #                                             'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                             'recast_field': False, 'native_type': {int}}}
    # },
    # 2: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_real',
    #     'try_to_force_type': False,
    #     'return_value': {'field_real': {"values_in_list": False,  "values_out_list": True, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 6,
    #                                     'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                     'native_type': {float}}}
    # },
    # 3: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_real_list',
    #     'try_to_force_type': False,
    #     'return_value': {'field_real_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 10,
    #                                          'type_precision': 5, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                          'native_type': {float}}}
    # },
    # 4: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_string',
    #     'try_to_force_type': False,
    #     'return_value': {'field_string': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 5,
    #                                       'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                       'native_type': {str}}},
    # },
    # 5: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_string_list',
    #     'try_to_force_type': False,
    #     'return_value': {'field_string_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8,
    #                                            'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                            'recast_field': False, 'native_type': {str}}}
    # },
    # 6: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_date',
    #     'try_to_force_type': False,
    #     'return_value': {'field_date': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.date}, 'type_int_bits': 0,
    #                                     'type_width': 10, 'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                     'recast_field': False, 'native_type': {datetime.date}}}
    # },
    # 7: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_time',
    #     'try_to_force_type': False,
    #     'return_value': {'field_time': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.time}, 'type_int_bits': 0,
    #                                     'type_width': 15, 'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                     'recast_field': False, 'native_type': {datetime.time}}}
    #
    # },
    # 8: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_datetime',
    #     'try_to_force_type': False,
    #     'return_value': {'field_datetime': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.datetime}, 'type_int_bits': 0,
    #                                         'type_width': 26, 'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                         'recast_field': False, 'native_type': {datetime.datetime}}}
    # },
    # 9: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_binary',
    #     'try_to_force_type': False,
    #     'return_value': {'field_binary': {"values_in_list": False,  "values_out_list": True, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201,
    #                                       'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                       'native_type': {bytes}}}
    # },
    # 10: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': ['field_string_list', 'field_integer'],
    #     'try_to_force_type': False,
    #     'return_value': {'field_string_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8,
    #                                            'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                            'recast_field': False, 'native_type': {str}},
    #                      'field_integer': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3,
    #                                        'type_precision': 0, 'NoneValue': False, 'index': 1, 'recast_field': False,
    #                                        'native_type': {int}}
    #                      }
    # },
    # 11: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': None,
    #     'try_to_force_type': False,
    #     'return_value': {
    #         'field_integer': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3,
    #                           'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                           'native_type': {int}},
    #         'field_integer_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 4,
    #                                'type_precision': 0, 'NoneValue': False, 'index': 1, 'recast_field': False,
    #                                'native_type': {int}},
    #         'field_real': {"values_in_list": False,  "values_out_list": True, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 6,
    #                        'type_precision': 0, 'NoneValue': False, 'index': 2, 'recast_field': False,
    #                        'native_type': {float}},
    #         'field_real_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 10,
    #                             'type_precision': 5, 'NoneValue': False, 'index': 3, 'recast_field': False,
    #                             'native_type': {float}},
    #         'field_string': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 5,
    #                          'type_precision': 0, 'NoneValue': False, 'index': 4, 'recast_field': False,
    #                          'native_type': {str}},
    #         'field_string_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8,
    #                               'type_precision': 0, 'NoneValue': False, 'index': 5, 'recast_field': False,
    #                               'native_type': {str}},
    #         'field_date': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.date}, 'type_int_bits': 0, 'type_width': 10,
    #                        'type_precision': 0, 'NoneValue': False, 'index': 6, 'recast_field': False,
    #                        'native_type': {datetime.date}},
    #         'field_time': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.time}, 'type_int_bits': 0, 'type_width': 15,
    #                        'type_precision': 0, 'NoneValue': False, 'index': 7, 'recast_field': False,
    #                        'native_type': {datetime.time}},
    #         'field_datetime': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.datetime}, 'type_int_bits': 0, 'type_width': 26,
    #                            'type_precision': 0, 'NoneValue': False, 'index': 8, 'recast_field': False,
    #                            'native_type': {datetime.datetime}},
    #         'field_binary': {"values_in_list": False,  "values_out_list": True, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201,
    #                          'type_precision': 0, 'NoneValue': False, 'index': 9, 'recast_field': False,
    #                          'native_type': {bytes}}}
    # },
    # 12: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_integer',
    #     'try_to_force_type': True,
    #     'return_value': {'field_integer': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3,
    #                                        'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                        'native_type': {int}, 'force_type': True}}
    # },
    # 13: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_integer_list',
    #     'try_to_force_type': True,
    #     'return_value': {'field_integer_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 4,
    #                                             'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                             'recast_field': False, 'native_type': {int}, 'force_type': True}}
    # },
    # 14: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_real',
    #     'try_to_force_type': True,
    #     'return_value': {'field_real': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 24, 'type_width': 6,
    #                                             'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                             'recast_field': True, 'native_type': {float}, 'force_type': True}}
    # },
    # 15: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_real_list',
    #     'try_to_force_type': True,
    #     'return_value': {'field_real_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 10,
    #                                          'type_precision': 5, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                          'native_type': {float}, 'force_type': True}}
    # },
    # 16: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_string',
    #     'try_to_force_type': True,
    #     'return_value': {'field_string': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 5,
    #                                       'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                       'native_type': {str}, 'force_type': True}},
    # },
    # 17: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_string_list',
    #     'try_to_force_type': True,
    #     'return_value': {'field_string_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8,
    #                                            'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                            'recast_field': False, 'native_type': {str}, 'force_type': True}}
    # },
    # 18: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_date',
    #     'try_to_force_type': True,
    #     'return_value': {'field_date': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.date}, 'type_int_bits': 0,
    #                                     'type_width': 10, 'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                     'recast_field': False,  'native_type': {datetime.date}, 'force_type': True}}
    # },
    # 19: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_time',
    #     'try_to_force_type': True,
    #     'return_value': {'field_time': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.time}, 'type_int_bits': 0,
    #                                     'type_width': 15, 'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                     'recast_field': False, 'native_type': {datetime.time}, 'force_type': True}}
    #
    # },
    # 20: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_datetime',
    #     'try_to_force_type': True,
    #     'return_value': {'field_datetime': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.datetime}, 'type_int_bits': 0,
    #                                         'type_width': 26, 'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                         'recast_field': False, 'native_type': {datetime.datetime},
    #                                         'force_type': True}}
    # },
    # 21: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': 'field_binary',
    #     'try_to_force_type': True,
    #     'return_value': {'field_binary': {"values_in_list": False,  "values_out_list": True, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201,
    #                                       'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                       'native_type': {bytes}, 'force_type': True}}
    # },
    # 22: {
    #     'geolayer': geolayer_attributes_only,
    #     'field_name': None,
    #     'try_to_force_type': True,
    #     'return_value': {
    #         'field_integer': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 3,
    #                                        'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                                        'native_type': {int}, 'force_type': True},
    #         'field_integer_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {int}, 'type_int_bits': 28, 'type_width': 4,
    #                                             'type_precision': 0, 'NoneValue': False, 'index': 1,
    #                                             'recast_field': False, 'native_type': {int}, 'force_type': True},
    #         'field_real': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 24, 'type_width': 6,
    #                                             'type_precision': 0, 'NoneValue': False, 'index': 2,
    #                                             'recast_field': True, 'native_type': {float}, 'force_type': True},
    #         'field_real_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 10,
    #                                          'type_precision': 5, 'NoneValue': False, 'index': 3, 'recast_field': False,
    #                                          'native_type': {float}, 'force_type': True},
    #         'field_string': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 5,
    #                                       'type_precision': 0, 'NoneValue': False, 'index': 4, 'recast_field': False,
    #                                       'native_type': {str}, 'force_type': True},
    #         'field_string_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 8,
    #                                            'type_precision': 0, 'NoneValue': False, 'index': 5,
    #                                            'recast_field': False, 'native_type': {str}, 'force_type': True},
    #         'field_date': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.date}, 'type_int_bits': 0,
    #                                     'type_width': 10, 'type_precision': 0, 'NoneValue': False, 'index': 6,
    #                                     'recast_field': False,  'native_type': {datetime.date}, 'force_type': True},
    #         'field_time': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.time}, 'type_int_bits': 0,
    #                                     'type_width': 15, 'type_precision': 0, 'NoneValue': False, 'index': 7,
    #                                     'recast_field': False, 'native_type': {datetime.time}, 'force_type': True},
    #         'field_datetime': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.datetime}, 'type_int_bits': 0,
    #                                         'type_width': 26, 'type_precision': 0, 'NoneValue': False, 'index': 8,
    #                                         'recast_field': False, 'native_type': {datetime.datetime},
    #                                         'force_type': True},
    #         'field_binary': {"values_in_list": False,  "values_out_list": True, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201,
    #                                       'type_precision': 0, 'NoneValue': False, 'index': 9, 'recast_field': False,
    #                                       'native_type': {bytes}, 'force_type': True},
    #     }
    # },
    # 23: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_integer',
    #     'try_to_force_type': True,
    #     'return_value': {'field_integer': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 24, 'type_width': 6,
    #                                        'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': True,
    #                                        'native_type': {float}, 'force_type': True}}
    # },
    # 24: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_integer_list',
    #     'try_to_force_type': True,
    #     'return_value': {'field_integer_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {int}, 'type_int_bits': 28,
    #                                             'type_width': 12, 'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                             'recast_field': True, 'native_type': {str, int, float},
    #                                             'force_type': True}}
    # },
    # 25: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_real',
    #     'try_to_force_type': True,
    #     'return_value': {'field_real': {"values_in_list": False,  "values_out_list": True, 'type_field': {float}, 'type_int_bits': 28, 'type_width': 7,
    #                                     'type_precision': 4, 'NoneValue': False, 'index': 0,
    #                                     'recast_field': True, 'native_type': {str, int}, 'force_type': True}}
    # },
    # 26: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_real_list',
    #     'try_to_force_type': True,
    #     'return_value': {'field_real_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {float}, 'type_int_bits': 28, 'type_width': 19,
    #                                          'type_precision': 4, 'NoneValue': False, 'index': 0, 'recast_field': True,
    #                                          'native_type': {str, int}, 'force_type': True}}
    # },
    # 27: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_string',
    #     'try_to_force_type': True,
    #     'return_value': {'field_string': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 26,
    #                                       'type_precision': 0, 'NoneValue': True, 'index': 0, 'recast_field': True,
    #                                       'native_type': {str, datetime.datetime}, 'force_type': True}},
    # },
    # 28: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_string_list',
    #     'try_to_force_type': True,
    #     'return_value': {'field_string_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 16,
    #                                            'type_precision': 0, 'NoneValue': True, 'index': 0,
    #                                            'recast_field': True, 'native_type': {str}, 'force_type': True}}
    # },
    # 29: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_date',
    #     'try_to_force_type': True,
    #     'return_value': {'field_date': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.date}, 'type_int_bits': 0,
    #                                     'type_width': 10, 'type_precision': 0, 'NoneValue': True, 'index': 0,
    #                                     'recast_field': False, 'native_type': {datetime.date}, 'force_type': True}}
    # },
    # 30: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_time',
    #     'try_to_force_type': True,
    #     'return_value': {'field_time': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0,
    #                                     'type_width': 15, 'type_precision': 0, 'NoneValue': False, 'index': 0,
    #                                     'recast_field': True, 'native_type': {str, datetime.time}, 'force_type': True}}
    #
    # },
    # 31: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_datetime',
    #     'try_to_force_type': True,
    #     'return_value': {'field_datetime': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.datetime}, 'type_int_bits': 0,
    #                                         'type_width': 26, 'type_precision': 0, 'NoneValue': True, 'index': 0,
    #                                         'recast_field': False, 'native_type': {datetime.datetime},
    #                                         'force_type': True}}
    # },
    # 32: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': 'field_binary',
    #     'try_to_force_type': True,
    #     'return_value': {'field_binary': {"values_in_list": False,  "values_out_list": True, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201,
    #                                       'type_precision': 0, 'NoneValue': True, 'index': 0, 'recast_field': True,
    #                                       'native_type': {str, bytes}, 'force_type': True}}
    # },
    # 33: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name':  None,
    #     'try_to_force_type': True,
    #     'return_value': {
    #         'field_integer': {"values_in_list": False,  "values_out_list": True, 'type_field': {int}, 'type_int_bits': 24, 'type_width': 6,
    #                                        'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': True,
    #                                        'native_type': {float}, 'force_type': True},
    #         'field_integer_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {int}, 'type_int_bits': 28,
    #                                             'type_width': 12, 'type_precision': 0, 'NoneValue': False, 'index': 1,
    #                                             'recast_field': True, 'native_type': {str, int, float},
    #                                             'force_type': True},
    #         'field_real': {"values_in_list": False,  "values_out_list": True, 'type_field': {float}, 'type_int_bits': 28, 'type_width': 7,
    #                                     'type_precision': 4, 'NoneValue': False, 'index': 2,
    #                                     'recast_field': True, 'native_type': {str, int}, 'force_type': True},
    #         'field_real_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {float}, 'type_int_bits': 28, 'type_width': 19,
    #                             'type_precision': 4, 'NoneValue': False, 'index': 3, 'recast_field': True,
    #                             'native_type': {str, int}, 'force_type': True},
    #         'field_string': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 26,
    #                                       'type_precision': 0, 'NoneValue': True, 'index': 4, 'recast_field': True,
    #                                       'native_type': {str, datetime.datetime}, 'force_type': True},
    #         'field_date': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.date}, 'type_int_bits': 0,
    #                                     'type_width': 10, 'type_precision': 0, 'NoneValue': True, 'index': 5,
    #                                     'recast_field': False, 'native_type': {datetime.date}, 'force_type': True},
    #         'field_time': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0,
    #                                     'type_width': 15, 'type_precision': 0, 'NoneValue': False, 'index': 6,
    #                                     'recast_field': True, 'native_type': {str, datetime.time}, 'force_type': True},
    #         'field_binary': {"values_in_list": False,  "values_out_list": True, 'type_field': {bytes}, 'type_int_bits': 0, 'type_width': 201,
    #                                       'type_precision': 0, 'NoneValue': True, 'index': 7, 'recast_field': True,
    #                                       'native_type': {str, bytes}, 'force_type': True},
    #         'field_string_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 16,
    #                               'type_precision': 0, 'NoneValue': True, 'index': 8,
    #                               'recast_field': True, 'native_type': {str}, 'force_type': True},
    #         'field_datetime': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.datetime}, 'type_int_bits': 0,
    #                            'type_width': 26, 'type_precision': 0, 'NoneValue': True, 'index': 9,
    #                            'recast_field': False, 'native_type': {datetime.datetime},
    #                            'force_type': True},
    #     }
    # },
    34: {
        'geolayer': geolayer_attributes_to_force_only,
        'field_name': 'field_integer_list',
        'try_to_force_type': False,
        'return_value': {'field_integer_list': {"values_in_list": True,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 28,
                                                'type_width': 12, 'type_precision': 0, 'NoneValue': False, 'index': 0,
                                                'recast_field': True, 'native_type': {str, int, float},
                                                }
        }
    },
    # 34: {
    #     'geolayer': geolayer_attributes_to_force_only,
    #     'field_name': None,
    #     'try_to_force_type': False,
    #     'return_value': {
    #         'field_integer': {"values_in_list": False,  "values_out_list": True, 'type_field': {float}, 'type_int_bits': 0, 'type_width': 6,
    #                           'type_precision': 0, 'NoneValue': False, 'index': 0, 'recast_field': False,
    #                           'native_type': {float}, },
    #         'field_integer_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 28,
    #                                'type_width': 12, 'type_precision': 0, 'NoneValue': False, 'index': 1,
    #                                'recast_field': True, 'native_type': {str, int, float},
    #                                },
    #         'field_real': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 28, 'type_width': 7,
    #                        'type_precision': 0, 'NoneValue': False, 'index': 2,
    #                        'recast_field': True, 'native_type': {str, int}, },
    #         'field_real_list': {"values_in_list": True,  "values_out_list": False, 'type_field': {str}, 'type_int_bits': 28, 'type_width': 19,
    #                             'type_precision': 0, 'NoneValue': False, 'index': 3, 'recast_field': True,
    #                             'native_type': {str, int}, },
    #         'field_string': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 26,
    #                          'type_precision': 0, 'NoneValue': True, 'index': 4, 'recast_field': True,
    #                          'native_type': {str, datetime.datetime}, },
    #         'field_date': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.date}, 'type_int_bits': 0,
    #                        'type_width': 10, 'type_precision': 0, 'NoneValue': True, 'index': 5,
    #                        'recast_field': False, 'native_type': {datetime.date}, },
    #         'field_time': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0,
    #                        'type_width': 15, 'type_precision': 0, 'NoneValue': False, 'index': 6,
    #                        'recast_field': True, 'native_type': {str, datetime.time}, },
    #         'field_binary': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 201,
    #                          'type_precision': 0, 'NoneValue': True, 'index': 7, 'recast_field': True,
    #                          'native_type': {str, bytes}, },
    #         'field_string_list': {"values_in_list": False,  "values_out_list": True, 'type_field': {str}, 'type_int_bits': 0, 'type_width': 16,
    #                               'type_precision': 0, 'NoneValue': True, 'index': 8,
    #                               'recast_field': False, 'native_type': {str}, },
    #         'field_datetime': {"values_in_list": False,  "values_out_list": True, 'type_field': {datetime.datetime}, 'type_int_bits': 0,
    #                            'type_width': 26, 'type_precision': 0, 'NoneValue': True, 'index': 9,
    #                            'recast_field': False, 'native_type': {datetime.datetime},
    #                            },
    #     }
    # }
}

# geolayer_fields_type_scan
print(test_function(geoformat.geolayer_fields_type_scan, geolayer_fields_type_scan_parameters))



