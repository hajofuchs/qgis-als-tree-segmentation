import os

from qgis.core import QgsProcessingProvider
from qgis.PyQt.QtGui import QIcon

from .algorithm import TreeSegmentationAlgorithm


class AlsTreeSegmentationProvider(QgsProcessingProvider):
    def id(self):
        return "alstreesegmentation"

    def name(self):
        return "ALS tree segmentation"

    def icon(self):
        return QIcon(os.path.join(os.path.dirname(__file__), "ALS_Tree_Segmentation_Logo.svg"))

    def loadAlgorithms(self):
        self.addAlgorithm(TreeSegmentationAlgorithm())
