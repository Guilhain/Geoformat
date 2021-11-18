class Integer(Field):
    pass

class IntegerList(Field):
    pass

class Real(Field):
    pass

class RealList(Field):
    pass

class String(Field):
    pass

class StringList(Field):
    pass

class Binary(Field):
    pass

class Date(Field):
    pass

class Time(Field):
    pass

class DateTime(Field):
    pass

class Boolean(Field):
    pass


class Field():

    def __init__(self, field_name, field_type, field_width, field_precision):

        self.name = field_name

class MetadataFields:
    """geolayer fields metadata"""

    def __init__(self):
        self.fields = {}

    def nb_fields(self):
        """
        the number of fields in geolayer
        """
        return len(self.fields)

    def field_name_list(self):
        """
        the list of fields in geolayer
        """
        return list(self.fields.keys())

    def field_add(field_metadata):

        pass

    def field_drop(self):
        pass
