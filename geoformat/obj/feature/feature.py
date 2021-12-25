from abc import ABC, abstractmethod

from geoformat.conversion.geometry_conversion import (
    wkb_to_geometry,
    geometry_to_wkb,
    geometry_to_bbox
)


def format_field_name(foo):

    def wrapper(self, field_name, *args, **kwargs):
        field_name = field_name.lower()
        if self._attributes is None:
            self._attributes = {}
        foo(self, field_name, *args, **kwargs)

    return wrapper

class AbstractFeature(ABC):

    def __init__(self, attributes=None, geometry=None):
        self._attributes = attributes
        self._geometry = geometry
        self._bbox = None

    @abstractmethod
    def attributes(self):
        pass

    @abstractmethod
    def geometry(self):
        pass

    def bbox(self):
        if self._bbox is None:
            self._bbox = geometry_to_bbox(geometry=self.geometry())

        return self._bbox

    @format_field_name
    def add_attributes_value(self, field_name, value):
        # create attributes if not exists
        if self.attributes() is None:
            self._attributes = {}
        # format field name
        # field_name = field_name.lower()
        if field_name not in self.attributes():
            self._attributes[field_name] = value
        else:
            raise Exception()

    @format_field_name
    def drop_field(self, field_name):
        field_name = field_name.lower()
        if field_name.lower() in self.attributes():
            del self._attributes[field_name.lower()]

    def __repr__(self):
        return {'attributes': self.attributes(), 'geometry': self.geometry()}

    def __str__(self):
        return str(self.__repr__())



class Feature(AbstractFeature):

    def attributes(self):
        return self._attributes

    def geometry(self):
        return self._geometry


class FeatureSerialized(Feature):

    def __init__(self, attributes=None, geometry=None):
        super().__init__(attributes, geometry)
        self._attributes = str(attributes)
        self._geometry = geometry_to_wkb(geometry)

    # @serialize_attributes
    def attributes(self):
        return eval(self._attributes)


    # @serialize_geometry
    def geometry(self):
        return wkb_to_geometry(self._geometry, bbox=False)


if __name__ == '__main__':
    from tests.data.features import (
        feature_dpt_data_and_geometry_a,
        feature_dpt_data_and_geometry_a_serialized,
        feature_dpt_data_and_geometry_b,
        feature_dpt_data_and_geometry_b_serialized,
        feature_dpt_data_and_geometry_c,
        feature_dpt_data_and_geometry_c_serialized,
        feature_dpt_data_and_geometry_d,
        feature_dpt_data_and_geometry_d_serialized
    )
    import sys
    from numbers import Number
    from collections import deque
    from collections.abc import Set, Mapping

    ZERO_DEPTH_BASES = (str, bytes, Number, range, bytearray)

    def getsize(obj_0):
        """Recursively iterate to sum size of object & members."""
        _seen_ids = set()

        def inner(obj):
            obj_id = id(obj)
            if obj_id in _seen_ids:
                return 0
            _seen_ids.add(obj_id)
            size = sys.getsizeof(obj)
            if isinstance(obj, ZERO_DEPTH_BASES):
                pass  # bypass remaining control flow and return
            elif isinstance(obj, (tuple, list, Set, deque)):
                size += sum(inner(i) for i in obj)
            elif isinstance(obj, Mapping) or hasattr(obj, 'items'):
                size += sum(inner(k) + inner(v) for k, v in getattr(obj, 'items')())
            # Check for custom object instances - may subclass above too
            if hasattr(obj, '__dict__'):
                size += inner(vars(obj))
            if hasattr(obj, '__slots__'):  # can have __slots__ with __dict__
                size += sum(inner(getattr(obj, s)) for s in obj.__slots__ if hasattr(obj, s))
            return size

        return inner(obj_0)

    features_list = [feature_dpt_data_and_geometry_a, feature_dpt_data_and_geometry_b, feature_dpt_data_and_geometry_c,
                    feature_dpt_data_and_geometry_d]

    features_serialized_list = [feature_dpt_data_and_geometry_a_serialized, feature_dpt_data_and_geometry_b_serialized,
                                feature_dpt_data_and_geometry_c_serialized, feature_dpt_data_and_geometry_d_serialized]

    for feature_dict in features_serialized_list: print(getsize(feature_dict))
    for feature_dict in features_list:

        feature_non_serialized = Feature(attributes=feature_dict.get('attributes'),
                                         geometry=feature_dict.get('geometry'))
        feature_serialized = FeatureSerialized(attributes=feature_dict.get('attributes'),
                                               geometry=feature_dict.get('geometry'))

        print(feature_non_serialized)
        print(feature_serialized)
        print(feature_non_serialized._geometry)
        print(feature_serialized._geometry)
        print(getsize(feature_serialized), getsize(feature_non_serialized), getsize(feature_non_serialized)/getsize(feature_serialized))
        print(feature_non_serialized.bbox())
        print(feature_serialized.bbox())
