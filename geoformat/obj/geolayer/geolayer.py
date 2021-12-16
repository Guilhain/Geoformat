from geoformat.obj.geolayer.geolayer_decorators import (
    _geolayer_i_feat_upper,
    _geolayer_add_feature_metadata_updater,
    _geolayer_delete_feature_metadata_updater,
    _geolayer_reinitialize_geolayer_variables
)

from geoformat.obj.geolayer.geolayer_metadata import MetadataGeolayerGeometryType

from geoformat.obj.feature import (
    Feature,
    FeatureSerialized
)

from geoformat.conf.fields_variable import (
    field_metadata_valid_type,
    field_metadata_width_required,
    field_metadata_precision_required
)
from geoformat.conf.fields_variable import (
    recast_black_list,
    geoformat_field_type_to_python_type
)

from geoformat.conf.format_data import value_to_iterable_value

from geoformat.conf.geometry_variable import GEOFORMAT_GEOMETRY_TYPE, GEOFORMAT_GEOMETRY_TYPE_TYPO_FORMATTED

from geoformat.conversion.fields_conversion import recast_field_value
from geoformat.conversion.metadata_conversion import reorder_metadata_field_index_after_field_drop
from geoformat.conversion.geometry_conversion import geometry_to_bbox
from geoformat.geoprocessing.geoparameters.bbox import bbox_union

from tests.data import geolayers


def _check_field_parameters(field_name, field_type, width, precision, index):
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


def _check_feature(feature, geolayer_field_metadata):
    """

    """
    _check_features_attributes(feature=feature, geolayer_field_metadata=geolayer_field_metadata)
    _check_feature_geometry(feature)

    return True


def _check_features_attributes(feature, geolayer_field_metadata):
    # feature_attributes = feature.get('attributes')
    feature_attributes = feature.attributes()
    if feature_attributes:
        for field_name, field_value in feature_attributes.items():
            field_name_lower = field_name.lower()
            # check if field_name exists in geolayer metadata
            if geolayer_field_metadata.get(field_name_lower, False) is False:
                raise Exception
            # check if field name exists twice or not (cause case insensitive in geolayer and case sensitive in Python
            # dict
            count_field_name_case_insensitive = len(
                [field_name for field_name in feature.attributes() if field_name.lower() in feature.attributes()])
            if count_field_name_case_insensitive > 1:  # TODO move this test when we create Geoformat Feature Object
                raise Exception


def _check_feature_geometry(feature):
    # feature_geometry = feature.get('geometry')
    feature_geometry = feature.geometry()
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


class Geolayer:
    """
    Create a geoformat geolayer.

    A geolayer is (geo) data structure that store structured (geo) data values.
    """

    def __init__(self, name, crs=None):

        # geolayer name
        self.name = name

        # metadata
        self.metadata = {}

        # metadata feature
        self.metadata_fields = {}

        # metadata geometry
        self.metadata_geometry = {}
        self.crs = crs
        self.geometry_type = MetadataGeolayerGeometryType()
        if self.crs:
            self.metadata_geometry['crs'] = self.crs

        if self.metadata_geometry:
            self.metadata['geometry_ref'] = self.metadata_geometry

        self._extent = None

        # features
        self.features = {}

        self._i_feat = 0


    def __iter__(self):
        self._current_i_feat = 0
        return self

    def __next__(self):
        try:
            i_feat_list = self.i_feat_list()
            iterator_i_feat = i_feat_list[self._current_i_feat]
            feature = geolayer.features[iterator_i_feat]
        except IndexError:
            raise StopIteration

        self._current_i_feat += 1
        return feature

    def i_feat_list(self):

        if self._i_feat_list is None:
            self._i_feat_list = list(geolayer.features.keys())

        return self._i_feat_list

    def field_exists(self, field_name):

        if self.metadata_fields:
            return_value = field_name.lower() in self.metadata_fields
        else:
            return_value = False

        return return_value

    def create_field(self, field_name, field_type, width=None, precision=None, index=None):

        # check if
        _check_field_parameters(field_name, field_type, width, precision, index)

        # lower field_name
        field_name = field_name.lower()

        field_dict = {'type': field_type}
        if width:
            field_dict['width'] = width
        if precision:
            field_dict['precision'] = precision

        # add index
        before_add_nb_field = self.nb_fields()
        field_dict['index'] = before_add_nb_field

        # add field to geolayer
        self.metadata_fields[field_name] = field_dict

        # update field index if necessary
        if index is not None and index != before_add_nb_field:
            self.update_field_index(field_name=field_name, new_index=index)

        # add fields to geolayer metadata
        if self.metadata.get('fields') is None:
            self.metadata['fields'] = self.metadata_fields

    def drop_field(self, field_name):
        """
        This function allow to drop a field in geolayer.

        :param field_name: field name in geolayer to drop.

        """

        field_metadata = self.metadata_fields
        if field_metadata:
            # initialize input
            field_name_to_drop = value_to_iterable_value(value=field_name, output_iterable_type=list)

            # delete field in metadata
            reorder_field_index = []
            for field_name in field_name_to_drop:
                if field_name in field_metadata:
                    reorder_field_index.append(field_metadata[field_name]['index'])
                    # delete field
                    del field_metadata[field_name]
                else:
                    raise Exception  # field does not exists in geolayer

            # reorder field index
            if reorder_field_index:
                self.metadata_fields = reorder_metadata_field_index_after_field_drop(
                    fields_metadata=field_metadata,
                    reorder_field_index=reorder_field_index
                )

            # delete field in features
            for i_feat, feature in geolayer.features.items():
                if feature.attributes():
                    for field_name in field_name_to_drop:
                        if field_name in feature.attributes():
                            del feature['attributes'][field_name]

        else:
            raise Exception  # there is no field in geolayer

    def field_name_list(self):

        return list(self.metadata_fields.keys())

    def _add_feature_attributes(self, feature, try_to_force_type, force_feature_attributes_insertion):

        geolayer_feature_attributes = {}
        # add attributes
        # feature_attributes = feature.get("attributes")
        feature_attributes = feature.attributes()
        if feature_attributes:
            if force_feature_attributes_insertion is False:
            # if force_feature_attibutes_insertion is True:
            #     geolayer_feature_attributes = {field_name.lower(): field_value for field_name, field_value in
            #                                    feature_attributes.items()}
            # else:
            #     geolayer_feature_attributes = {}

                for field_name, field_value in feature_attributes.items():
                    field_name = field_name.lower()
                    field_name_metadata = self.metadata_fields[field_name]
                    recast_python_type = geoformat_field_type_to_python_type[field_name_metadata.get('type')]
                    field_value_recast = recast_field_value(
                        field_value=field_value,
                        recast_value_to_python_type=recast_python_type,
                        resize_value_width=field_name_metadata.get('width'),
                        resize_value_precision=field_name_metadata.get('precision'),
                    )
                    if try_to_force_type is False and field_value != field_value_recast:
                        raise Exception  # value must be recast to be insert into geolayer

                    geolayer_feature_attributes[field_name] = field_value_recast

        return geolayer_feature_attributes

    def _add_feature_geometry(self, feature):

        feature_geometry = feature.get("geometry")
        geolayer_feature_geometry = {}
        if feature_geometry:
            feature_geometry_type = GEOFORMAT_GEOMETRY_TYPE_TYPO_FORMATTED[feature_geometry['type'].upper()]
            if feature_geometry_type.upper() == 'GEOMETRYCOLLECTION':
                coordinates_or_geometries = 'geometries'
            else:
                coordinates_or_geometries = 'coordinates'
            feature_geometry_coordinates_or_geometry = feature_geometry[coordinates_or_geometries]
            geolayer_feature_geometry = {'type': feature_geometry_type,
                                         coordinates_or_geometries: feature_geometry_coordinates_or_geometry}

        return geolayer_feature_geometry

    @_geolayer_i_feat_upper
    @_geolayer_reinitialize_geolayer_variables
    @_geolayer_add_feature_metadata_updater
    def add_feature(self, feature, try_to_force_type=False, force_feature_attributes_insertion=False):
        """
        Add feature to geolayer
        """

        # check feature
        _check_feature(feature, geolayer_field_metadata=self.metadata_fields)

        # TODO put this in Geoformat Feature Object when created
        # geolayer_feature = {}
        # add attributes
        # geolayer_feature_attributes = self._add_feature_attributes(
        #     feature=feature,
        #     try_to_force_type=try_to_force_type,
        #     force_feature_attributes_insertion=force_feature_attributes_insertion
        # )
        # if geolayer_feature_attributes:
        #     # add attributes in feature
        #     geolayer_feature['attributes'] = geolayer_feature_attributes
        #
        # # add geometry
        # geolayer_feature_geometry = self._add_feature_geometry(feature=feature)
        # if geolayer_feature_geometry:
        #     # add geometry in feature
        #     geolayer_feature['geometry'] = geolayer_feature_geometry

        # add feature to geolayer
        self.features[self._i_feat] = feature

    @_geolayer_reinitialize_geolayer_variables
    @_geolayer_delete_feature_metadata_updater
    def delete_feature(self, i_feat):
        # extent value must be reinitialised
        del self.features[i_feat]


    def extent(self):
        """Get geographical geolayer's bbox extent"""
        if self._extent is None:
            geolayer_bbox = ()
            for i_feat, feature in self.features.items():
                feature_geometry = feature.geometry()
                if feature_geometry:
                    feature_bbox = geometry_to_bbox(feature_geometry)
                    geolayer_bbox = bbox_union(geolayer_bbox, feature_bbox)
            self._extent = geolayer_bbox

        return self._extent

    def nb_features(self):
        """
        the number of features in geoalyer
        """

        return len(self.features)

    def nb_fields(self):
        """
        the number of fields in geolayer
        """
        return len(self.metadata_fields)

    def recast_field(
            self,
            field_name_to_recast,
            recast_to_geoformat_type=None,
            rename_to=None,
            resize_width=None,
            resize_precision=None,
            reindex=None
    ):
        """
        This function allow to recast a field.

        :param field_name_to_recast: field name that we want to recast
        :param recast_to_geoformat_type: if you want to change field type enter a new field type
        :param rename_to: if you want rename field enter new field name
        :param resize_width: if you want to resize width enter new width
        :param resize_precision: if you want to change field precision enter new precision
        :param reindex: if you want to change field index position enter new index.
        :return: field recasted on geolayer
        """

        # update metadata
        input_field_metadata = self.metadata_fields[field_name_to_recast]
        input_field_type = input_field_metadata['type']
        # check if recasting is compatible with actual type
        if recast_to_geoformat_type in recast_black_list[input_field_type]:
            raise Exception("Input type {input_type} cannot recast to {recast_type} type".format(
                input_type=input_field_type,
                recast_type=recast_to_geoformat_type
            ))

        if recast_to_geoformat_type is not None:
            output_field_metadata = {'type': recast_to_geoformat_type}
        else:
            output_field_metadata = {'type': input_field_metadata['type']}

        # width
        if output_field_metadata['type'] in {'Real', 'RealList', 'String', 'StringList'}:
            if resize_width is not None:
                output_field_metadata['width'] = resize_width
            else:
                if "width" in input_field_metadata:
                    output_field_metadata['width'] = input_field_metadata['width']
                    # if we swap from Real to String  because of the comma width must take +1
                    if 'Real' in input_field_metadata['type'] and 'String' in output_field_metadata['type']:
                        output_field_metadata['width'] += 1
                    resize_width = output_field_metadata['width']
                else:
                    raise Exception("resize_width must be filled for type : {data_type}".format(
                        data_type=output_field_metadata['type']))

        # precision
        if output_field_metadata['type'] in {'Real', 'RealList'}:
            if resize_precision is not None:
                output_field_metadata['precision'] = resize_precision
            else:
                if "precision" in input_field_metadata:
                    output_field_metadata['precision'] = input_field_metadata['precision']
                    resize_precision = output_field_metadata['precision']
                else:
                    raise Exception(
                        "resize_precision must be filled for {data_type} type".format(
                            data_type=output_field_metadata['type']))

        # add index if exists
        if 'index' in input_field_metadata:
            output_field_metadata['index'] = input_field_metadata['index']

        # write output metadata in
        if input_field_metadata != output_field_metadata:
            self.metadata_fields[field_name_to_recast] = output_field_metadata

        # re index
        if reindex is not None:
            output_fields_metadata = self.update_field_index(
                field_name=field_name_to_recast,
                new_index=reindex
            )
            self.metadata_fields = output_fields_metadata

        # rename field in metadata
        if rename_to is not None:
            if rename_to in self.metadata_fields:
                raise Exception('field {rename_to} still exists on geolayer'.format(rename_to=rename_to))
            if rename_to != field_name_to_recast:
                self.metadata_fields[rename_to] = self.metadata_fields[field_name_to_recast]
                del self.metadata_fields[field_name_to_recast]

        # define python type to recast
        recast_to_python_type = geoformat_field_type_to_python_type[output_field_metadata['type']]

        # value in list or not
        if output_field_metadata['type'] in {'IntegerList', 'RealList', 'StringList'}:
            in_list = True
        else:
            in_list = False

        # loop over features
        for i_feat, feature in self.features.items():
            # if attributes in feature
            if 'attributes' in feature:
                if field_name_to_recast in feature['attributes']:
                    feature_field_name_value = feature['attributes'][field_name_to_recast]
                    feature_field_name_type = type(feature_field_name_value)

                    if feature_field_name_type == list:
                        # if value in list and output is not in list we have to recast value in str
                        if in_list is False:
                            feature_field_name_value = str(feature_field_name_value)
                    else:
                        # if result must be in list
                        if in_list is True:
                            try:
                                eval_feature_field_name_value = eval(feature_field_name_value)
                                # force eval_feature_field_name_value to be in list type
                                eval_feature_field_name_value = value_to_iterable_value(
                                    value=eval_feature_field_name_value,
                                    output_iterable_type=list
                                )
                            except (TypeError, NameError, ValueError):
                                eval_feature_field_name_value = [feature_field_name_value]
                            # put value in list in any case
                            if isinstance(eval_feature_field_name_value, list):
                                feature_field_name_value = eval_feature_field_name_value
                            else:
                                feature_field_name_value = [eval_feature_field_name_value]

                    # recast value(s)
                    feature_field_name_value = recast_field_value(
                        field_value=feature_field_name_value,
                        recast_value_to_python_type=recast_to_python_type,
                        resize_value_width=resize_width,
                        resize_value_precision=resize_precision
                    )

                    # saving recasting data
                    feature['attributes'][field_name_to_recast] = feature_field_name_value

                    # update field_name change
                    if rename_to is not None:
                        feature['attributes'][rename_to] = feature['attributes'][field_name_to_recast]
                        del feature['attributes'][field_name_to_recast]

    def update_field_index(self, field_name, new_index):
        """
        This function allow to change field's index position.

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
                            nb_fields=self.nb_fields() - 1))
                else:
                    raise Exception('new index for field name {field_name} must be superior or equal than 0'.format(
                        field_name=field_name))
        else:
            raise Exception('field name {field_name} not exists'.format(field_name=field_name))

        return self.metadata_fields


def geolayer_dict_to_geolayer_object(geolayer_dict, serialize=False):
    """
    From geolayer saving in dct return a geofomat geolayer object
    """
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
    if serialize is True:
        FeatureObj = FeatureSerialized
    else:
        FeatureObj = Feature

    for i_field, feature in geolayer_dict['features'].items():
        feature_obj = FeatureObj(attributes=feature.get('attributes'), geometry=feature.get('geometry'))
        geolayer_obj.add_feature(feature_obj)



    return geolayer_obj


def compare_geolayer_creation(geolayer_to_compare, iteration=100):
    """
    from a dict geolayer create a mega geolayer and compare time to create it

    compare geolayer creation between :
        - creating geolayer object / adding field structure / adding feature one after one
        - use feature_list_to_geolayer function

    : param geolayer_to_compare: geolayer in dict format
    : param iteration: number of iteration for creating mega geolayer
    """

    import time
    now = time.time()
    mega_feature_list = []
    for i in range(iteration):
        mega_feature_list.extend([feature for i_feat, feature in geolayer_to_compare['features'].items()])
    time_to_create_features_list = time.time() - now
    print('time_to_create_features_list', time_to_create_features_list)
    print('nb_features', len(mega_feature_list))

    from geoformat.conversion.feature_conversion import feature_list_to_geolayer
    now = time.time()
    mega_geolayer_dict = feature_list_to_geolayer(feature_list=mega_feature_list, geolayer_name='mega_geolayer',
                                                  bbox_extent=False)
    time_to_create_mega_geolayer_with_feature_list_to_geolayer = time.time() - now
    print('time_to_create_mega_geolayer_with_feature_list_to_geolayer',
          time_to_create_mega_geolayer_with_feature_list_to_geolayer)

    now = time.time()
    geolayer = geolayer_dict_to_geolayer_object(mega_geolayer_dict)
    time_to_create_mega_geolayer_with_geolayer_dict_to_geolayer_object = time.time() - now
    print('time_to_create_mega_geolayer_with_geolayer_dict_to_geolayer_object',
          time_to_create_mega_geolayer_with_geolayer_dict_to_geolayer_object)

    print('ratio :',
          time_to_create_mega_geolayer_with_feature_list_to_geolayer / time_to_create_mega_geolayer_with_geolayer_dict_to_geolayer_object)


if __name__ == '__main__':
    import time
    geolayer_dict = geolayers.geolayer_paris_velib
    geolayer = geolayer_dict_to_geolayer_object(geolayer_dict)
    print(geolayer)
    print(geolayer.metadata.keys())
    print(geolayer.metadata_fields)
    print(geolayer.metadata_geometry)
    print(geolayer.nb_features())
    print('Geometry type', geolayer.geometry_type)
    print()

    ### Test extent
    now = time.time()
    geolayer.extent()
    print('first extent call', time.time()-now)
    now = time.time()
    print(geolayer.extent())
    print('second extent call', time.time() - now, 10)
    geolayer.add_feature(feature=Feature(geometry={'type': "Point", "coordinates": [-10, -10]}))
    now = time.time()
    print(geolayer.extent())
    print('third extent call after inserting new feature', time.time()-now)
    now = time.time()
    print(geolayer.extent())
    print('fivest extent call', time.time() - now)
    print()


    field_name_to_drop = 'actualisation de la donnée'
    print(geolayer.drop_field(field_name_to_drop))
    print(geolayer.field_exists(field_name_to_drop))
    print(geolayer.field_name_list)
    print(geolayer.metadata_fields)

    field_name_to_drop = 'identifiant station'
    print(geolayer.drop_field(field_name_to_drop))
    print(geolayer.field_exists(field_name_to_drop))
    print(geolayer.field_name_list)
    print(geolayer.metadata_fields)
    # # # compare
    # compare_geolayer_creation(geolayer_to_compare=geolayer_dict, iteration=10000)
    # # creating geolayer with field structure then add features is 100 x much faster than use feature_list_to_geolayer
    # # when only geometry 100x much faster  <-- we have to optimize this in feature_list_to_geolayer
    # # WARNING : bbox_extent option is very slow
    # # when only data 2x much faster
    # # when data and geometry 40x much faster
