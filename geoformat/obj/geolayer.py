
class Geolayer:
    """
    Create a geoformat geolayer.

    A Geolayer is (geo) data structure that store structured (geo) data values.
    """

    def __init__(self, name, crs=None):

        self.name = name
        if crs:
            self.crs = None

        self.metadata = {}
        self.fields_metadata = {}
        self.features = {}

    def create_field(self, field_name, field_type, width=None, precision=None):

        # TODO add check input variable

        if field_type in {}

        field_name = field_name.lower()

        if self.fields_metadata:
            # check if field does not exists
            if self.fields_metadata.get(field_name, False) is False:
                self.fields_metadata[]


    def drop_field(self, name):
        pass

    def add_feature(self, feature, force_field_conversion=False):
        pass

    def delete_feature(self, i_feat):
        pass

    def get_extent(self):
        """Get geographical Geolayer's bbox extent"""
        pass

    def nb_features(self):

        return len(self.features)

def geolayer_dict_to_geolayer_object(geolayer_dict):

    name = geolayer_dict['metadata']['name']
    geometry_ref = geolayer_dict['metadata'].get('geometry_ref')
    crs = geometry_ref.get('crs')

    # create object
    geolayer_obj = Geolayer(name=name, crs=crs)

    # create field structure
    fields_metadata = geolayer_dict['metadata'].get('fields')
    if fields_metadata:
        for field_name, field_dict in fields_metadata.items():
            field_type = fields_metadata.get('type')
            width = fields_metadata.get('width')
            precision = fields_metadata.get('precision')
            geolayer_obj.create_field(field_name=field_name, field_type=field_type, width=width, precision=precision)

    # add features

if __name__ == '__main__':

