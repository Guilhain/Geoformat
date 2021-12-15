from geoformat.obj.metadata.abstract_metadata import FeatureMetadata


class MetadataGeolayerGeometryType(FeatureMetadata):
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
