from abc import ABC, abstractmethod


class FeatureMetadata(ABC):
    def __init__(self):
        self._ventilate = {}

    @abstractmethod
    def add(self, i_feat, feature):
        pass

    @abstractmethod
    def delete(self, i_feat, value):
        pass

    def ventilate(self):
        return self._ventilate

    def data(self):
        return set(self._ventilate.keys())

    def __repr__(self):
        return str(self.data())


