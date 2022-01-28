from geoformat.conf.fields_variable import (
    field_metadata_valid_type,
    field_metadata_width_required,
    field_metadata_precision_required
)


class Field:

    def __init__(self, field_name, field_type, field_width=None, field_precision=None):

        if self._check_field_name(field_name=field_name):
            self.name = field_name.lower()

            if self._check_field_type(field_type=field_type) is True:
                self.type = field_type

                if self._check_field_width(field_width=field_width) is True:
                    self.width = field_width

                if self._check_field_precision(field_precision=field_precision) is True:
                    self.precision = field_precision

        self.i_field = None

    def _check_field_name(self, field_name):
        """
            Check field_name :
                must be string
                does not begin by a number
        """
        if isinstance(field_name, str):
            if field_name[0].isnumeric() is True:
                raise Exception
        else:
            raise Exception

        return True


    def _check_field_type(self, field_type):
        """
        Check if field type is a geoformat field type
        """
        if field_type not in field_metadata_valid_type:
            raise Exception

        return True


    def _check_field_width(self,  field_width):
        """
        Check if width is necessary and is well formatted
        """
        if self.type in field_metadata_width_required:
            if not isinstance(field_width, int):
                raise Exception
            output_true = True
        else:
            output_true = False

        return output_true

    def _check_field_precision(self,  field_precision):
        """
        Check if precision is necessary and is well formatted
        """
        if self.type in field_metadata_precision_required:
            if not isinstance(field_precision, int):
                raise Exception
            output_true = True
        else:
            output_true = False

        return output_true

    def add_i_field(self, i_field):
        self.i_field = i_field

    def __repr__(self):
        return str(self.__dict__)

    def __str__(self):
        return str(self.__repr__())



if __name__ == '__main__':

    print(Field(field_name='int', field_type='Integer'))
    print(Field(field_name='intlist', field_type='IntegerList'))
    print(Field(field_name='real', field_type='Real', field_width=50, field_precision=2))
    print(Field(field_name='realist', field_type='RealList', field_width=50, field_precision=2))
    print(Field(field_name='str', field_type='String', field_width=250))
    print(Field(field_name='strlist', field_type='StringList', field_width=250))
    print(Field(field_name='bin', field_type='Binary'))
    print(Field(field_name='date', field_type='Date'))
    print(Field(field_name='time', field_type='Time'))
    print(Field(field_name='datetime', field_type='DateTime'))
    print(Field(field_name='bool', field_type='Boolean'))


