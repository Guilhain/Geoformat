
def _geolayer_add_feature_metadata_updater(foo):

    def wrapper(self, feature):
        # add feature to geolayer
        foo(self, feature)
        # update geolayer's feature metadata
        feature_geometry = feature.get("geometry")
        if feature_geometry:
            geometry_type = feature_geometry["type"]
            self.geometry_type.add(i_feat=self._i_feat, value=geometry_type)

    return wrapper


def _geolayer_delete_feature_metadata_updater(foo):

    def wrapper(self, i_feat):
        # save feature geometry
        feature_geometry = self.features[i_feat].get("geometry")
        # remove feature to geolayer
        foo(self, i_feat)
        # update geolayer's feature metadata
        if feature_geometry:
            self.geometry_type.delete(i_feat=i_feat, value=feature_geometry['type'])

    return wrapper

def _geolayer_i_feat_upper(foo):

    def wrapper(self, *args, **kwargs):
        foo(self, *args, **kwargs)
        self._i_feat += 1

    return wrapper


def _geolayer_reinitialize_geolayer_variables(foo):
    """
    reinitialize geolayer's variables when add or remove feature
        variable list:
        - _extent,
        - _i_feat_list
    """
    def wraper(self, *args, **kwargs):
        foo(self, *args, **kwargs)
        self._i_feat_list = None
        self._extent = None

    return wraper
