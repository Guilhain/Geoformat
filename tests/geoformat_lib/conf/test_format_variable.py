from tests.test_all import test_function

from geoformat_lib.conf.format_variable import value_to_iterable_value

value_to_iterable_value_parameters = {
    0: {
        "value": 'foo',
        "return_value": ['foo']
    },
    1: {
        "value": 'foo',
        "output_iterable_type": list,
        "return_value": ['foo']
    },
    2: {
        "value": 'foo',
        "output_iterable_type": tuple,
        "return_value": ('foo',)
    },
    3: {
        "value": 'foo',
        "output_iterable_type": set,
        "return_value": {'foo'}
    },
    4: {
        "value": ['foo'],
        "return_value": ['foo']
    },
    5: {
        "value": ('foo',),
        "return_value": ['foo']
    },
    6: {
        "value": {'foo'},
        "return_value": ['foo']
    },
    7: {
        "value": ['foo'],
        "output_iterable_type": tuple,
        "return_value": ('foo',)
    },
    8: {
        "value": ('foo',),
        "output_iterable_type": tuple,
        "return_value": ('foo',)
    },
    9: {
        "value": {'foo'},
        "output_iterable_type": tuple,
        "return_value": ('foo',)
    },
    10: {
        "value": ['foo'],
        "output_iterable_type": set,
        "return_value": {'foo'}
    },
    11: {
        "value": ('foo',),
        "output_iterable_type": set,
        "return_value": {'foo'}
    },
    12: {
        "value": {'foo'},
        "output_iterable_type": set,
        "return_value": {'foo'}
    },
    13: {
        "value": ['foo', 'bar'],
        "output_iterable_type": set,
        "return_value": {'foo', 'bar'}
    },
    14: {
        "value": ('foo', 'bar'),
        "output_iterable_type": set,
        "return_value": {'foo', 'bar'}
    },
    15: {
        "value": {'foo', 'bar'},
        "output_iterable_type": set,
        "return_value": {'bar', 'foo'}
    },
    16: {
        "value": ['foo', 'bar'],
        "output_iterable_type": tuple,
        "return_value": ('foo', 'bar')
    },
    17: {
        "value": ('foo', 'bar'),
        "output_iterable_type": tuple,
        "return_value": ('foo', 'bar')
    },
    18: {
        "value": ['foo', 'bar'],
        "output_iterable_type": list,
        "return_value": ['foo', 'bar']
    },
    19: {
        "value": ('foo', 'bar'),
        "output_iterable_type": list,
        "return_value": ['foo', 'bar']
    },

}


def test_all():
    # value_to_iterable_value
    print(test_function(value_to_iterable_value, value_to_iterable_value_parameters))


if __name__ == '__main__':
    test_all()