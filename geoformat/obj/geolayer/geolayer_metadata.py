from geoformat.obj.field.field import Field
from geoformat.obj.field.field_decorator import _geolayer_i_field_upper
from geoformat.obj.metadata.abstract_metadata import MetadataGeolayer, MetadataFeature


class MetadataGeolayerField(MetadataGeolayer):
    """
    Structure of the fields associated to a geolayer.

    This class also allows you to organize the order of appearance of the fields (i_field) when displaying or converting
    geolayer to another format.

    When a field is added or dropped, the order of appearance of the field (i_field) is reassigned
    """

    def __init__(self):

        super().__init__()
        self._i_field = 0

    def __repr__(self):
        return {field_name: self._metadata[field_name] for field_name in self.field_name_list()}

    def __str__(self):
        return str(self.__repr__())

    def __iter__(self):
        self.field_metadata_iter = iter(self._metadata.items())
        return self

    def __next__(self):
        return next(self.field_metadata_iter)

    def _check_field_exists(self, field):

        if field.name in self._metadata:
            raise Exception

        return True

    def _check_i_field(self, field, wanted_i_field):
        """
        check if regular i_field is compatible with wanted_i_field if not we update it
        """
        # add regular i_field
        field.add_i_field(self._i_field)
        if wanted_i_field is not None and field.i_field != wanted_i_field:
            # if i_field is different to wanted_i_field we update it
            self.update_field_index(field_name=field.name, new_i_field=wanted_i_field)

    @_geolayer_i_field_upper
    def add(self, field, i_field=None):
        """
        Add field to geolayer metadata attribute to each field an i_field.
            i_field indicate field position in geolayer. This variable is not really usefull we use it essentially when
            we want to export geolayer in another format or for cosmetic geolayer printing.
        """

        # check if field not yet exist on geolayer
        self._check_field_exists(field)
        self._metadata[field.name] = field
        # check i_field value after adding
        self._check_i_field(field, i_field)

    def nb_fields(self):

        return len(self._metadata)

    def field_name_list(self):

        field_name_list = [None] * self.nb_fields()
        for field_name, field in self._metadata.items():
            field_name_list[field.i_field] = field_name

        return field_name_list


    def field_exists(self, field_name):

        return field_name.lower() in self._metadata


    def update_field_index(self, field_name, new_i_field):
        """
        This function allow to change field's index position.

        :param field_name: field_name that we want to re index
        :param new_i_field: new index
        :return: fields_metadata updated
        """
        # check if field exists in self.fields_metadata
        if field_name in self._metadata:
            field_name_original_index = self._metadata[field_name].i_field

            if new_i_field != field_name_original_index:
                # check if new index is superior or equal than 0
                if new_i_field >= 0:
                    # check if new index is not superior than existing
                    if new_i_field < self.nb_fields():
                        for i_field, (field_name_in_metadata, field_metadata) in enumerate(
                                self._metadata.items()):
                            # get index value for field_name_in_metadata / create it if not exists
                            field_name_in_metadata_idx = field_metadata.i_field

                            # update index for field name
                            if field_name_in_metadata == field_name:
                                self._metadata[field_name_in_metadata].i_field = new_i_field
                            else:
                                # re index other fields
                                # minus index when field index is between field_name_original_index and new_index
                                if field_name_original_index < field_name_in_metadata_idx <= new_i_field:
                                    self._metadata[field_name_in_metadata].i_field -= 1
                                    field_name_in_metadata_idx -= 1

                                # plus indexes when field index is between new_index and field_name_original_index
                                if new_i_field <= field_name_in_metadata_idx < field_name_original_index:
                                    self._metadata[field_name_in_metadata].i_field += 1
                    else:
                        raise Exception('new index filed name cannot be superior to {nb_fields}'.format(
                            nb_fields=self.nb_fields() - 1))
                else:
                    raise Exception('new index for field name {field_name} must be superior or equal than 0'.format(
                        field_name=field_name))
        else:
            raise Exception('field name {field_name} not exists'.format(field_name=field_name))

    def reorder_metadata_field_index_after_field_drop(self, i_field_reorder_list):
        """
        This function is used when a field is deleted in a geolayer.

        Reorder "index" key in fields_metadata for step(s) specified in reorder_field_index.

        :param i_field_reorder_list: list that contains original index to delete field.

        """

        # sort index
        i_field_reorder_list.sort()
        # loop on each index
        for i_field in reversed(i_field_reorder_list):
            for field_name, field_metadata in self._metadata.items():
                if field_metadata.i_field > i_field:
                    field_metadata.i_field = field_metadata.i_field - 1

    # @_reorder_i_field
    def drop(self, field_name):

        # delete field in metadata
        i_field_reorder_list = []
        if field_name in self._metadata:
            i_field_reorder_list.append(self._metadata[field_name].i_field)
            # delete field
            del self._metadata[field_name]
            self._i_field -= 1
        else:
            raise Exception  # field does not exists in geolayer

        # reorder field index
        if i_field_reorder_list:
            self.reorder_metadata_field_index_after_field_drop(
                i_field_reorder_list=i_field_reorder_list
            )

    def get_field_metadata(self, field_name):

        return self._metadata[field_name.lower()]


class MetadataGeolayerGeometryType(MetadataFeature):
    def add(self, i_feat, value):
        if value in self.ventilate():
            self._ventilate[value].update([i_feat])
        else:
            self._ventilate[value] = {i_feat}

    def delete(self, i_feat, value):
        # delete i_feat in ventilate dict
        self._ventilate[value].remove(i_feat)
        # if none i_feat inside ventilate value we delete value in self.ventilate
        if not self._ventilate[value]:
            del self._ventilate[value]



if __name__ == '__main__':

    field_a = Field(field_name='int', field_type='Integer')
    field_b = Field(field_name='intlist', field_type='IntegerList')
    field_c = Field(field_name='real', field_type='Real', field_width=50, field_precision=2)
    field_d = Field(field_name='realist', field_type='RealList', field_width=50, field_precision=2)
    field_e = Field(field_name='str', field_type='String', field_width=250)
    field_f = Field(field_name='strlist', field_type='StringList', field_width=250)
    field_g = Field(field_name='bin', field_type='Binary')
    field_h = Field(field_name='date', field_type='Date')
    field_i = Field(field_name='time', field_type='Time')
    field_j = Field(field_name='datetime', field_type='DateTime')
    field_k = Field(field_name='bool', field_type='Boolean')

    fields = [field_a, field_b, field_c, field_d, field_e, field_f, field_g, field_h, field_i, field_j, field_k]
    fields_metadata = MetadataGeolayerField()

    for field in fields:
        fields_metadata.add(field)

    print(fields_metadata)
    fields_metadata.drop('bool')
    print(fields_metadata)
    print(fields_metadata._i_field)
    fields_metadata.drop('strlist')
    print(fields_metadata)
    print(fields_metadata._i_field)
    fields_metadata.drop('int')
    print(fields_metadata)
    print(fields_metadata._i_field)
    fields_metadata.add(field_f, 4)
    print(fields_metadata)
    print(fields_metadata._i_field)
