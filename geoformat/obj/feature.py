from abc import ABC, abstractmethod

from geoformat.conversion.geometry_conversion import wkb_to_geometry


class AbstractFeature(ABC):

    def __init__(self, attributes=None, geometry=None):
        self._attributes = attributes
        self._geometry = geometry

    @abstractmethod
    def attributes(self):
        pass

    @abstractmethod
    def geometry(self):
        pass

    def __repr__(self):
        return {'attributes': self.attributes(), 'geometry': self.geometry()}

    def __str__(self):
        return str(self.__repr__())


class Feature(AbstractFeature):

    def attributes(self):
        return self._attributes

    def geometry(self):
        return self._geometry


class FeatureSerialized(AbstractFeature):

    def attributes(self):
        return eval(self._attributes)

    def geometry(self):
        return wkb_to_geometry(self._geometry, bbox=False)


if __name__ == '__main__':
    from tests.data.features import feature_dpt_data_and_geometry_a, feature_dpt_data_and_geometry_a_serialized

    feature_non_serialized = Feature(attributes=feature_dpt_data_and_geometry_a.get('attributes'),
                                     geometry=feature_dpt_data_and_geometry_a.get('geometry'))
    feature_serialized = FeatureSerialized(attributes=feature_dpt_data_and_geometry_a_serialized.get('attributes'),
                                           geometry=feature_dpt_data_and_geometry_a_serialized.get('geometry'))

    print(feature_non_serialized)
    print(feature_serialized)
