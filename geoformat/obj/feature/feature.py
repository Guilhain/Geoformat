from abc import ABC, abstractmethod

from geoformat.conf.fields_variable import (
    field_metadata_width_required,
    field_metadata_precision_required
)
from geoformat.conf.geometry_variable import GEOFORMAT_GEOMETRY_TYPE
from geoformat.conversion.feature_conversion import features_fields_type_scan, fields_scan_to_fields_metadata
from geoformat.conversion.geometry_conversion import (
    wkb_to_geometry,
    geometry_to_wkb,
)
from geoformat.obj.attributes.attributes import Attributes


class AbstractFeature(ABC):

    @abstractmethod
    def attributes(self):
        pass

    @abstractmethod
    def get_field_value(self, field_name):
        pass

    @abstractmethod
    def geometry(self):
        pass



class Feature(AbstractFeature):
    """

    How to verify a feature format ?
        1. check input attribut dict format (if provided)
            1.1 if geolayer fields metadata -> verify compatibility
        2. check input geometry dict format (if provided)
            2.1 if geolayer geometry metadata -> verify compatibility (not yet implemented in geolayer)


    """

    def __init__(self, attributes=None, geometry=None, geolayer_fields_metadata=None):
        self._attributes = None
        if attributes:
            self._attributes = Attributes(attributes)

        self._geometry = None
        if geometry:
            if isinstance(geometry, dict):
                geometry_method =
            elif isinstance(geometry, )
                geometry_method =
            else:
                raise Exception() # wrong geometry formatting

            self._geometry = geometry_method(geometry)   # TODO create a Geometry object / make distinction between Geojson and
                                                         # TODO Geometry Object ?-

        # check geolayer fields constraints TODO put it in Attributes ?
        self.add_geolayer_fields_metadata(geolayer_fields_metadata)

    # def _check_feature(feature, geolayer_field_metadata):
    #     """
    #
    #     """
    #     # TODO put in Feature Object
    #     _check_features_attributes(feature=feature, geolayer_field_metadata=geolayer_field_metadata)
    #     _check_feature_geometry(feature)
    #
    #     return True

    def _check_attributes_compatibility_with_geolayer_fields_metadata(self, geolayer_field_metadata):
        """
        When a geolayer field metadata is filled we check that Attrbiutes is compatible with geolayer fiels metadata
        """
        if geolayer_field_metadata:
            self.get_attributes_field_metadata()
            for field_name, field_metadata in self._metadata_field:
                if geolayer_field_metadata.field_exists(field_name) is True:
                    geolayer_feature_field_name_metadata = geolayer_field_metadata.get_field_metadata(
                        field_name=field_name)

                    if field_metadata.type != geolayer_feature_field_name_metadata.type:
                        raise
                    else:
                        if field_metadata.type in field_metadata_width_required:
                            if field_metadata.width > geolayer_feature_field_name_metadata.width:
                                raise
                        if field_metadata.type in field_metadata_precision_required:
                            if field_metadata.precision > geolayer_feature_field_name_metadata.precision:
                                raise
                else:
                    raise Exception  # field {field_name} does not exists in geolayer

    def _check_feature_geometry(self, feature_geometry):
        # TODO put in Geometry Object
        if feature_geometry:
            feature_geometry_type = feature_geometry.get("type")
            if feature_geometry_type.upper() not in GEOFORMAT_GEOMETRY_TYPE:
                raise Exception

            if feature_geometry_type.upper() == 'GEOMETRYCOLLECTION':
                for geometry in feature_geometry['geometries']:
                    self._check_feature_geometry(feature_geometry=geometry)
            else:
                feature_geometry_coordinates = feature_geometry.get('coordinates')
                if feature_geometry_coordinates:  # if coordinates not empty
                    # TODO inspect coordinates
                    pass
                else:
                    raise Exception

    def add_geolayer_fields_metadata(self, geolayer_fields_metadata):


        self._check_attributes_compatibility_with_geolayer_fields_metadata(geolayer_field_metadata=geolayer_fields_metadata)


    def get_attributes_field_metadata(self, try_to_force=False):

        features_fields_scan = features_fields_type_scan(
            geolayer_or_feature_list=[eval(self.__repr__())],
            field_name_filter=None,
            try_to_force_type=try_to_force,
            fields_index=True
        )
        self._metadata_field = MetadataGeolayerField()
        for field_name, field_dict in fields_scan_to_fields_metadata(fields_scan=features_fields_scan).items():
            field = Field(field_name=field_name, field_type=field_dict.get('type'), field_width=field_dict.get('width'), field_precision=field_dict.get('precision'))
            self._metadata_field.add(field)


    def attributes(self):
        return self._attributes

    def get_field_value(self, field_name):

        return self._attributes.get_field_value(field_name=field_name)

    def geometry(self):

        return self._geometry

    def bbox(self):
        # TODO move to geometry class when created
        if self._bbox is None:
            self._bbox = geometry_to_bbox(geometry=self.geometry())

        return self._bbox

    def __repr__(self):
        return str({'attributes': self.attributes().__repr__(), 'geometry': self.geometry().__repr__()})

    def __str__(self):
        return self.__repr__()



class FeatureSerialized(Feature):

    def __init__(self, attributes=None, geometry=None):
        super().__init__(attributes, geometry)
        self._attributes = str(self._attributes)
        self._geometry = geometry_to_wkb(self._geometry)

    # @serialize_attributes
    def attributes(self):
        return eval(self._attributes)

    def get_field_value(self, field_name):
        pass
        # TODO write something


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

    # for feature_dict in features_serialized_list: print(getsize(feature_dict))
    # for feature_dict in features_list:
    #
    #     feature_non_serialized = Feature(attributes=feature_dict.get('attributes'),
    #                                      geometry=feature_dict.get('geometry'))
    #     feature_serialized = FeatureSerialized(attributes=feature_dict.get('attributes'),
    #                                            geometry=feature_dict.get('geometry'))
    #
    #     print(feature_non_serialized)
    #     # print(feature_serialized)
    #     print(feature_non_serialized._geometry)
    #     # print(feature_serialized._geometry)
    #     print(getsize(feature_serialized), getsize(feature_non_serialized), getsize(feature_non_serialized)/getsize(feature_serialized))
    #     # print(feature_non_serialized.bbox())
    #     print(feature_serialized.bbox())
    #     print(feature_non_serialized.attributes())
    #     feature_non_serialized.attributes()['CODE_DEPT'] = 66
    #     print(feature_non_serialized.attributes())
    #     print()


    feature = Feature(attributes={'TOTO': 'prout'})
    print(feature.attributes())
    print(feature)

    feature = Feature(attributes={'TOTO': 'prout'})
    feature.attributes().drop_field(field_name='toto')
    print(feature.attributes())

    # feature = Feature(attributes={954: 'prout'})
    # print(feature)

    # check Feature with geolayer metadata attribution

    from tests.data.features import (
        feature_dpt_data_only_a,
        feature_dpt_data_only_b,
        feature_dpt_data_only_c,
        feature_dpt_data_only_d,
        feature_dpt_geometry_only_a,
    )
    from tests.data.fields_metadata import (
        geolayer_data_fields_metadata_complete
    )
    feature_a = Feature(attributes=feature_dpt_data_only_a['attributes'])
    feature_b = Feature(attributes=feature_dpt_data_only_b['attributes'])
    feature_c = Feature(attributes=feature_dpt_data_only_c['attributes'])
    feature_d = Feature(attributes=feature_dpt_data_only_d['attributes'])

    from geoformat.obj.field.field import Field
    from geoformat.obj.geolayer.geolayer_metadata import MetadataGeolayerField

    field_metadata = MetadataGeolayerField()
    for field_name, field_data in geolayer_data_fields_metadata_complete.items():
        #
        field = Field(
            field_name=field_name,
            field_type=field_data.get('type'),
            field_width=field_data.get('width'),
            field_precision=field_data.get('precision')
        )
        field_metadata.add(field)

    feature_a.add_geolayer_fields_metadata(field_metadata)
    feature_b.add_geolayer_fields_metadata(field_metadata)
    feature_c.add_geolayer_fields_metadata(field_metadata)
    feature_d.add_geolayer_fields_metadata(field_metadata)

    geolayer_data_fields_metadata_complete = {
        'CODE_DEPT': {'type': 'String', 'width': 2, 'precision': 2},
        'NOM_DEPT': {'type': 'String', 'width': 5}
    }
    field_metadata_2 = MetadataGeolayerField()
    for field_name, field_metadata in geolayer_data_fields_metadata_complete.items():
        field_metadata_2.add(
            Field(
                field_name=field_name,
                field_type=field_metadata.get('type'),
                field_width=field_metadata.get('width'),
                field_precision=field_metadata.get('precision')
            )
        )

    # feature_a.add_geolayer_fields_metadata(field_metadata_2)  # WILL FAIL
    # feature_a = Feature(attributes=feature_dpt_data_only_a['attributes'], geolayer_fields_metadata=field_metadata_2)  # WILL FAIL TOO


    feature_a = Feature(geometry=feature_dpt_geometry_only_a['geometry'])
    print(feature_a)


