import datetime

date_time_value = datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999)
date_value = date_time_value.date()
time_value = date_time_value.time()

geolayer_attributes_only = {
    'metadata': {'name': 'attributes_only'},
    'features': {
        0: {"attributes": {
            "field_integer": 586,
            "field_integer_list": [5879, 8557],
            "field_real": 8789.,
            "field_real_list": [89798.3654, 8757.97568],
            "field_string": "salut",
            "field_string_list": ["bonjour", "monsieur"],
            "field_date": date_value,
            "field_time": time_value,
            "field_datetime": date_time_value,
            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
            "field_boolean": True
            }
        }
    }
}

geolayer_attributes_to_force_only = {
    'metadata': {'name': 'geolayer_attributes_to_force_only'},
    'features': {
        0: {"attributes": {
            "field_integer": 586.,  # 0
            "field_integer_list": "[5879, 8557]",  # 1
            "field_real": "8789.98",  # 2
            "field_real_list": "[89798.3654, 8757.]",  # 3
            "field_string": None,  # 4
            # missing intentionaly field_string_list  # 9
            "field_date": date_value,  # 5
            "field_time": '18:41:04',  # 6
            # missing intentionaly date_time  # 10
            "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",  # 7
            "field_boolean": True,  # 8
            #"field_none": None,
        }},
        1: {"attributes": {
            "field_integer": 1466.,
            "field_integer_list": [987, 2345.],
            "field_real": 8789,
            "field_real_list": [2, 5],
            "field_string": "salut",
            "field_string_list": "['hi', 'mister']",
            # missing intentionaly field_date
            "field_time": time_value,
            "field_datetime": date_time_value,
            "field_binary": b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba',
            "field_boolean": False,
            #"field_none": None,
        }},
        2: {"attributes": {
            "field_integer": 149.,
            "field_integer_list": [987, 2345.],
            "field_real": 8789,
            "field_real_list": [2, 5],
            "field_string": date_time_value,
            "field_string_list": "['hi', 'mister']",
            # missing intentionaly field_date
            "field_time": time_value,
            "field_datetime": date_time_value,
            "field_binary": None,
            "field_boolean": 1,
            # "field_none": None,
        }}
    }
}

geolayer_attributes_to_force_only_2 = {
    'metadata': {'name': 'geolayer_attributes_to_force_only'},
    'features': {
        0: {"attributes": {'test': "['stop', 'covid']"}},
        1: {"attributes": {'test': ['stop', 'aids']}},
        2: {"attributes": {'test': [42]}}
    }
}