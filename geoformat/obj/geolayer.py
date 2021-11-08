from geoformat.conf.fields_variable import (
    field_metadata_valid_type,
    field_metadata_width_required,
    field_metadata_precision_required
)

from geoformat.conf.geometry_variable import GEOFORMAT_GEOMETRY_TYPE, GEOFORMAT_GEOMETRY_TYPE_TYPO_FORMATTED

from geoformat.conversion.feature_conversion import features_fields_type_scan, fields_scan_to_fields_metadata

from tests.data import geolayers

class Geolayer:
    """
    Create a geoformat geolayer.

    A Geolayer is (geo) data structure that store structured (geo) data values.
    """

    def __init__(self, name, crs=None):

        # geolayer name
        self.name = name

        # metadata
        self.metadata = {}
        self.metadata_fields = {}
        self.metadata_geometry = {}

        # features
        self.features = {}
        self.crs = crs
        if self.crs:
            self.metadata_geometry['crs'] ={'crs': self.crs, 'type': set()}
            self.metadata['geometry_ref'] = self.metadata_geometry

        self._i_feat = 0

    def field_exists(self, field_name):

        if self.metadata_fields:
            return_value = field_name.lower() in self.metadata_fields
        else:
            return_value = False

        return return_value

    def _check_field_parameters(self, field_name, field_type, width, precision, index):

        # check field_name (python type and name don't begin by number)
        if isinstance(field_name, str):
            if field_name[0].isnumeric() is True:
                raise Exception
        else:
            raise Exception

        # check width and precision
        if field_type in field_metadata_valid_type:
            if field_type in field_metadata_width_required and width is None:
                raise Exception
            else:
                if width:
                    if isinstance(width, int) is False:
                        raise Exception
            if field_type in field_metadata_precision_required and precision is None:
                raise Exception
            else:
                if precision:
                    if isinstance(precision, int) is False:
                        raise Exception
        else:
            raise Exception

        # check index
        if index:
            if isinstance(index, int) is False:
                raise Exception

        return True

    def create_field(self, field_name, field_type, width=None, precision=None, index=None):

        # check if
        self._check_field_parameters(field_name, field_type, width, precision, index)

        # lower field_name
        field_name = field_name.lower()

        field_dict = {'type': field_type}
        if width:
            field_dict['width'] = width
        if precision:
            field_dict['precision'] = precision
           
        # add index
        before_add_nb_field = self.nb_field()
        field_dict['index'] = before_add_nb_field
        
        # add field to geolayer
        self.metadata_fields[field_name] = field_dict
        
        # update field index if necessary
        if index is not None and index != before_add_nb_field:
            self.update_field_index(field_name=field_name, new_index=index)

        # add fields to geolayer metadata
        if self.metadata.get('fields') is None:
            self.metadata['fields'] = self.metadata_fields

    def drop_field(self, name):
        pass

    def get_field_name_list(self):

        return list(self.metadata_fields.keys())

    def _check_feature(self, feature, try_to_force_type):

        self._check_features_attributes(feature=feature, try_to_force_type=try_to_force_type)
        self._check_feature_geometry(feature)

        return True

    def _check_features_attributes(self, feature, try_to_force_type):

        feature_attributes = feature.get('attributes')
        if feature_attributes:
            for field_name, field_value in feature_attributes.items():
                # check if field_name exists
                if self.metadata_fields.get(field_name.lower(), False) is False:
                    print(field_name, self.metadata_fields.keys())
                    raise Exception

            # check field type
            feature_fields_scan = features_fields_type_scan(
                geolayer_or_feature_list=[feature],
                field_name_filter=self.get_field_name_list(),
                try_to_force_type=try_to_force_type,
                fields_index=False
            )
            feature_field_metadata = fields_scan_to_fields_metadata(feature_fields_scan)

            # for each feature's field check
            for field_name, feature_field_dict in feature_field_metadata.items():

                geolayer_field_dict = self.metadata_fields[field_name]

                if feature_field_dict['type'] != geolayer_field_dict['type']:
                    raise Exception
                if feature_field_dict.get('width') > geolayer_field_dict.get('width'):
                    raise Exception
                if feature_field_dict.ger('precision') > geolayer_field_dict.get('precision'):
                    raise Exception

    def _check_feature_geometry(self, feature):

        feature_geometry = feature.get('geometry')
        if feature_geometry:
            feature_geometry_type = feature_geometry.get("type")
            if feature_geometry_type.upper() not in GEOFORMAT_GEOMETRY_TYPE:
                raise Exception
            if feature_geometry_type.upper() == 'GEOMETRYCOLLECTION':
               coordinates_or_geometries = 'geometries'
            else:
                coordinates_or_geometries = 'coordinates'

            feature_geometry_coordinates_or_geometries = feature_geometry.get(coordinates_or_geometries)
            if feature_geometry_coordinates_or_geometries:
                # TODO inspect coordinates
                pass
            else:
                raise Exception

    def add_feature(self, feature, try_to_force_type=False):

        # check feature
        self._check_feature(feature, try_to_force_type=try_to_force_type)

        geolayer_feature = {}
        # add attributes
        feature_attributes = feature.get("attributes")
        if feature_attributes:
            geolayer_feature['attributes'] = {field_name.lower(): field_value for field_name, field_value in feature_attributes.items()}
        # add geometry
        feature_geometry = feature.get("geometry")
        if feature_geometry:
            feature_geometry_type = GEOFORMAT_GEOMETRY_TYPE_TYPO_FORMATTED[feature_geometry['type'].upper()]
            if feature_geometry_type.upper() == 'GEOMETRYCOLLECTION':
               coordinates_or_geometries = 'geometries'
            else:
                coordinates_or_geometries = 'coordinates'
            feature_geometry_coordinates_or_geometry = feature_geometry[coordinates_or_geometries]
            geolayer_feature['geometry'] = {'type': feature_geometry_type, coordinates_or_geometries: feature_geometry_coordinates_or_geometry}
            # add geometry type to geolayer metadata
            if self.metadata_geometry:
                self.metadata_geometry['type'].update(feature_geometry_type)
            else:
                self.metadata_geometry['type'] = set(feature_geometry_type)


        # add feature to geolayer
        self.features[self._i_feat] = geolayer_feature
        self._i_feat += 1


    def delete_feature(self, i_feat):
        pass

    def extent(self):
        """Get geographical Geolayer's bbox extent"""
        pass

    def nb_features(self):

        return len(self.features)
    
    def nb_field(self):
        
        return len(self.metadata_fields)

    def update_field_index(self, field_name, new_index):
        """
        This function allow to change field's index position.

        :param fields_metadata: geolayer fields metadata
        :param field_name: field_name that we want to re index
        :param new_index: new index
        :return: fields_metadata updated
        """
        # check if field exists in self.fields_metadata
        if field_name in self.metadata_fields:
            field_name_original_index = self.metadata_fields[field_name]['index']

            if new_index != field_name_original_index:
                # check if new index is superior or equal than 0
                if new_index >= 0:
                    # check if new index is not superior than existing
                    if new_index < len(self.metadata_fields):
                        for i_field, (field_name_in_metadata, field_metadata) in enumerate(
                                self.metadata_fields.items()):
                            # get index value for field_name_in_metadata / create it if not exists
                            field_name_in_metadata_idx = field_metadata['index']

                            # update index for field name
                            if field_name_in_metadata == field_name:
                                self.metadata_fields[field_name_in_metadata]['index'] = new_index
                            else:
                                # re index other fields
                                # minus index when field index is between field_name_original_index and new_index
                                if field_name_original_index < field_name_in_metadata_idx <= new_index:
                                    self.metadata_fields[field_name_in_metadata]['index'] -= 1
                                    field_name_in_metadata_idx -= 1

                                # plus indexes when field index is between new_index and field_name_original_index
                                if new_index <= field_name_in_metadata_idx < field_name_original_index:
                                    self.metadata_fields[field_name_in_metadata]['index'] += 1
                    else:
                        raise Exception('new index filed name cannot be superior to {nb_fields}'.format(
                            nb_fields=self.nb_field() - 1))
                else:
                    raise Exception('new index for field name {field_name} must be superior or equal than 0'.format(
                        field_name=field_name))
        else:
            raise Exception('field name {field_name} not exists'.format(field_name=field_name))

        return self.metadata_fields

def geolayer_dict_to_geolayer_object(geolayer_dict):

    name = geolayer_dict['metadata']['name']
    geometry_ref = geolayer_dict['metadata'].get('geometry_ref')
    if geometry_ref:
        crs = geometry_ref.get('crs')
    else:
        crs = None

    # create object
    geolayer_obj = Geolayer(name=name, crs=crs)

    # create field structure
    fields_metadata = geolayer_dict['metadata'].get('fields')
    if fields_metadata:
        for field_name, field_dict in fields_metadata.items():
            field_type = field_dict.get('type')
            width = field_dict.get('width')
            precision = field_dict.get('precision')
            geolayer_obj.create_field(field_name=field_name, field_type=field_type, width=width, precision=precision)

    # add features
    for i_field, feature in geolayer_dict['features'].items():
        geolayer_obj.add_feature(feature)

    return geolayer_obj

if __name__ == '__main__':
    geolayer = geolayer_dict_to_geolayer_object(geolayers.geolayer_fr_dept_data_only)
    print(geolayer)
    print(geolayer.metadata.keys())
    print(geolayer.metadata_fields)
    print(geolayer.metadata_geometry)
    print(geolayer.features)


