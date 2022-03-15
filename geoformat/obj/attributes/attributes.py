from geoformat.obj.attributes.attributes_decorator import duplicate_field_name, formatted_field_name, format_field_name


class Attributes:

    def __init__(self, attributes, geolayer_field_metadata=None):
        self._attributes = self._add_attributes(attributes=attributes)
        if geolayer_field_metadata:
            self._field_metadata = geolayer_field_metadata

    @duplicate_field_name
    def _add_attributes(self, attributes):
        return {formatted_field_name(field_name): field_value for field_name, field_value in attributes.items()}

    def attributes(self):
        """return attributes stored in object"""
        return self._attributes

    def get_field_value(self, field_name):
        """return for givent field name associate value"""
        format_field_name = formatted_field_name(field_name)
        if format_field_name in self.field_name_list():
            return self._attributes[format_field_name]
        else:
            raise Exception()

    def items(self):

        return self._attributes.items()

    def field_name_list(self):

        return set(self._attributes.keys())

    def drop_field(self, field_name):
        format_field_name = formatted_field_name(field_name)
        if format_field_name in self._attributes:
            del self._attributes[format_field_name]

    def __repr__(self):
        return self.attributes()

    def __str__(self):
        return str(self.__repr__())

    # def add_attributes_value(self, field_name, value):
    #     # create attributes if not exists
    #     if self.attributes() is None:
    #         self._attributes = {}
    #     # format field name
    #     # field_name = field_name.lower()
    #     if field_name not in self.attributes():
    #         self._attributes[field_name] = value
    #     else:
    #         raise Exception()

    # @field_name_lower
    # def drop_field(self, field_name):
    #     field_name = field_name.lower()
    #     if field_name.lower() in self.attributes():
    #         del self._attributes[field_name.lower()]= {}
    #     # format field name
    #     # field_name = field_name.lower()
    #     if field_name not in self.attributes():
    #         self._attributes[field_name] = value
    #     else:
    #         raise Exception()

    # @field_name_lower
    # def drop_field(self, field_name):
    #     field_name = field_name.lower()
    #     if field_name.lower() in self.attributes():
    #         del self._attributes[field_name.lower()]


if __name__ == '__main__':

    attributes_a = Attributes(attributes={'TOTO': 'prout'})
    print(attributes_a)
    attributes_b = Attributes(attributes={'TOTO': 'prout', 'villE': 'Paris', 'code_postal': 75018})
    print(attributes_b)
    try:
        attributes_c = Attributes(attributes={954: 'prout'})
        print(attributes_c)
    except:
        print('error numeric field detected')
    try:
        attributes_c = Attributes(attributes={'TOTO': 'prout', 'toto': 'pet', 'Toto': 'caca'})
        print(attributes_c)
    except:
        print('error duplicate field detected')

    print(attributes_b.get_field_value('VILLE'))

    attributes_b.drop_field('VilLe')
