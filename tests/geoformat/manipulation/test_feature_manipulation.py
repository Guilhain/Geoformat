import datetime

from geoformat.conf.error_messages import field_exists

from geoformat.manipulation.feature_manipulation import (
    rename_field_in_feature
)

from tests.data.features import (
    feature_attributes_only
)

from test_all import test_function

rename_field_in_feature_parameters = {
    0: {
        "feature": feature_attributes_only,
        "old_field_name": "field_string_list",
        "new_field_name": "string_list",
        "return_value": {
            'attributes': {'field_integer': 586, 'field_integer_list': [5879, 8557], 'field_real': 8789.97568,
                           'field_real_list': [89798.3654, 8757.97568], 'field_string': 'salut', 'field_none': None,
                           'field_date': datetime.date(2020, 3, 31), 'field_time': datetime.time(11, 22, 10, 999),
                           'field_datetime': datetime.datetime(2020, 3, 31, 11, 22, 10, 999),
                           'field_binary': b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
                           'field_boolean': True, 'string_list': ['bonjour', 'monsieur']}},
    },
    1: {
        "feature": feature_attributes_only,
        "old_field_name": "foo",
        "new_field_name": "string_list",
        "return_value": feature_attributes_only,
    },
    3: {
        "feature": feature_attributes_only,
        "old_field_name": "field_string_list",
        "new_field_name": "field_string",
        "return_value": field_exists.format(field_name="field_string"),
    }
}


def test_all():
    # rename_field_in_feature
    print(test_function(rename_field_in_feature, rename_field_in_feature_parameters))


if __name__ == '__main__':
    test_all()
