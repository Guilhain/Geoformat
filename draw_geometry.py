import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch
import numpy as np
from typing import Dict, List
from matplotlib.patches import Circle

from geoformat.conversion.coordinates_conversion import force_rhr_polygon_coordinates
from geoformat.conversion.geometry_conversion import geometry_to_bbox


class DrawGeometry:

    def __init__(self, geometry: Dict, style: Dict = None):
        self.geometry = geometry
        self.bbox = geometry_to_bbox(geometry=self.geometry)
        self.fig, self.ax = plt.subplots()
        self.style = style

        # TODO (update geometry type to style type)

    def create_codes(self, num_points: int) -> List[int]:
        """Creates a list of Path codes for a given number of points in a geometry."""
        return [Path.MOVETO] + [Path.LINETO] * (num_points - 1)

    def validate_coordinates(self, coordinates) -> bool:
        """
        Checks if the provided coordinates are non-empty and valid for plotting.
        Returns True if coordinates are valid, False otherwise.
        """
        if coordinates:
            if isinstance(coordinates[0], (list, tuple)):
                return any(coords for coords in coordinates)
            return True
        return False

    def plot_point(self, coordinates: List[float], style: Dict = None) -> None:
        """Plots a single Point."""

        print(style)

        radius = style.get('radius', 1)  # Rayon du cercle
        linewidth = style.get('linewidth', 1)  # Largeur du contour du cercle
        alpha = style.get('alpha', 1.0)  # Transparence du cercle
        edgecolor = style.get('edgecolor', 'black')  # Couleur du contour du cercle
        facecolor = style.get('circle-color',
                              'red')  # Couleur de remplissage du cercle, utilisez 'circle-color' comme clé par cohérence

        print('radius', radius)
        # Créer un cercle à la position spécifiée avec les styles définis
        circle = Circle((coordinates[0], coordinates[1]), radius=radius, linewidth=linewidth, alpha=alpha,
                        edgecolor=edgecolor, facecolor=facecolor)

        # Ajouter le cercle aux axes pour l'affichage
        self.ax.add_patch(circle)
        # self.ax.plot(coordinates[0], coordinates[1], 'ro')  # 'ro' for red dot

    def plot_line_string(self, coordinates: List[List[float]], style: Dict = None) -> None:
        """Plots a single LineString."""
        verts = np.array(coordinates)
        path = Path(verts)
        patch = PathPatch(path, edgecolor='blue', lw=5, facecolor='none')
        self.ax.add_patch(patch)

    def plot_polygon(self, coordinates: List[List[List[float]]]) -> None:
        """Processes the coordinates of a polygon and adds it to the plot."""
        coordinates = force_rhr_polygon_coordinates(coordinates=coordinates)
        verts = None
        codes = []

        for ring in coordinates:
            ring_verts = np.array(ring)
            if verts is None:
                verts = ring_verts
            else:
                verts = np.concatenate([verts, ring_verts])
            codes += self.create_codes(len(ring))

        path = Path(verts, codes)
        patch = PathPatch(path, facecolor='lightblue', edgecolor='black', lw=2)
        self.ax.add_patch(patch)

    def plot_multi_point(self, coordinates: List[List[float]], style: Dict = None) -> None:
        """Plots a MultiPoint geometry."""
        for pt in coordinates:
            if pt:
                self.plot_point(pt, style=style)

    def plot_multi_line_string(self, coordinates: List[List[List[float]]], style: Dict = None) -> None:
        """Plots a MultiLineString geometry."""
        for ls in coordinates:
            if ls:
                self.plot_line_string(ls)

    def plot_multi_polygon(self, coordinates: List[List[List[List[float]]]], style: Dict = None) -> None:
        """Plots a MultiPolygon geometry."""
        for poly in coordinates:
            if poly:
                self.plot_polygon(poly)

    def plot_geometry(self, geometry: Dict, style: Dict) -> None:
        """Plots a single geometry based on its type."""
        geometry_type = geometry['type']
        geometry_handlers = {
            'Point': self.plot_point,
            'MultiPoint': self.plot_multi_point,
            'LineString': self.plot_line_string,
            'MultiLineString': self.plot_multi_line_string,
            'Polygon': self.plot_polygon,
            'MultiPolygon': self.plot_multi_polygon
        }

        if geometry_type in geometry_handlers:
            handler = geometry_handlers[geometry_type]
            coordinates = geometry.get('coordinates', [])
            if self.validate_coordinates(coordinates=coordinates) is True:
                handler(coordinates=coordinates, style=style)

    def expand_bbox(self) -> (float, float, float, float):

        if self.bbox:
            x_diff = self.bbox[2] - self.bbox[0]
            y_diff = self.bbox[3] - self.bbox[1]

            x_margin = x_diff * 0.1 or 1
            y_margin = y_diff * 0.1 or 1
            expand_bbox = self.bbox[0] - x_margin, self.bbox[1] - y_margin, self.bbox[2] + x_margin, self.bbox[
                3] + y_margin
        else:
            expand_bbox = (-1, -1, 1, 1)

        return expand_bbox

    def plot(self) -> None:
        """Main method to plot the geometry."""

        # plot geometry and apply style
        if self.geometry['type'] == 'GeometryCollection':
            for geometry in self.geometry['geometries']:
                self.plot_geometry(geometry, style=self.style)
        else:
            self.plot_geometry(self.geometry, style=self.style)

        # add margin
        margin = self.expand_bbox()
        self.ax.set_xlim(margin[0], margin[2])
        self.ax.set_ylim(margin[1], margin[3])

        plt.gca().set_aspect('equal', adjustable='box')
        plt.show()


from tests.data.geometries import (
    POINT,
    POINT_EMPTY,
    MULTIPOINT,
    MULTIPOINT_EMPTY,
    LINESTRING,
    LINESTRING_EMPTY,
    POLYGON,
    POLYGON_EMPTY,
    MULTILINESTRING,
    MULTILINESTRING_EMPTY,
    MULTIPOLYGON,
    MULTIPOLYGON_EMPTY,
    GEOMETRYCOLLECTION,
    GEOMETRYCOLLECTION_EMPTY,
    LINESTRING_loire,
    LINESTRING_loire_3857,
    MULTILINESTRING_loire_katsuragawa_river_3857,
    POLYGON_france,
    MULTIPOLYGON_france_japan_3857,
    GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan,

)

#
# DrawGeometry(POINT_EMPTY).plot()
# DrawGeometry(MULTIPOINT_EMPTY).plot()
# DrawGeometry(LINESTRING_EMPTY).plot()
# DrawGeometry(MULTILINESTRING_EMPTY).plot()
# DrawGeometry(POLYGON_EMPTY).plot()
# DrawGeometry(MULTIPOLYGON_EMPTY).plot()
# DrawGeometry(POINT).plot()
# DrawGeometry(MULTIPOINT).plot()
# DrawGeometry(LINESTRING).plot()
# DrawGeometry(MULTILINESTRING).plot()
# DrawGeometry(MULTIPOLYGON).plot()
# DrawGeometry(POLYGON).plot()
# DrawGeometry(GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan).plot()
# DrawGeometry(GEOMETRYCOLLECTION).plot()
# DrawGeometry(GEOMETRYCOLLECTION_EMPTY).plot()
# DrawGeometry(LINESTRING_loire).plot()
# DrawGeometry(LINESTRING_loire_3857).plot()
# DrawGeometry(MULTILINESTRING_loire_katsuragawa_river_3857).plot()

polygon_test_coordinates = [
    [[0, 0], [0, 1], [1, 1], [1, 0], [0, 0]],
    [[0.1, 0.6], [0.1, 0.9], [0.4, 0.9], [0.4, 0.6], [0.1, 0.6]],
    [[0.6, 0.1], [0.6, 0.4], [0.9, 0.4], [0.9, 0.1], [0.6, 0.1]],
    [[0.6, 0.6], [0.6, 0.9], [0.9, 0.9], [0.9, 0.6], [0.6, 0.6]],
    [[0.1, 0.1], [0.1, 0.4], [0.4, 0.4], [0.4, 0.1], [0.1, 0.1]]

]

polygon_triangle_test_coordinates = [
    [[0, 0], [0.5, 1], [1, 0], [0, 0]],
    [[0.1, 0.1], [0.3, 0.5], [0.5, 0.1], [0.1, 0.1]],
    [[0.5, 0.1], [0.7, 0.5], [0.9, 0.1], [0.5, 0.1]],
    [[0.3, 0.5], [0.5, 0.9], [0.7, 0.5], [0.3, 0.5]]
]

# from geoformat.conversion.coordinates_conversion import format_coordinates
#
# polygon_triangle_test_coordinates_translate = format_coordinates(
#     coordinates_list_tuple=polygon_triangle_test_coordinates, translate=(2, -1))
#
# print("polygon_triangle_test_coordinates_translate", polygon_triangle_test_coordinates_translate)
#
# multipolygon_test_coordinates = [polygon_test_coordinates, polygon_triangle_test_coordinates_translate]
#
# polygon_geometry = {"type": "Polygon", "coordinates": polygon_triangle_test_coordinates_translate}
# multipolygon_geometry = {"type": "MultiPolygon", "coordinates": multipolygon_test_coordinates}
# geometry = multipolygon_geometry
# print(geometry)
# DrawGeometry(geometry).plot()

# | `fill-antialias`        | -     | -    | Yes     | `antialiased` in `fill`          | Whether to antialias the edges of polygons.                                   |
# | `fill-opacity`          | -     | -    | Yes     | `alpha` in `fill`                | Transparency of polygon fill.                                                 |
# | `fill-color`            | -     | -    | Yes     | `color` in `fill`                | Color of the polygon fill.                                                    |
# | `fill-outline-color`    | -     | -    | Yes     | `edgecolor` in `fill`            | Color of the polygon's edge.                                                  |
# | `fill-pattern`          | -     | -    | Yes     | N/A                              | Filling polygons with patterns isn't directly supported in matplotlib.        |
# | `fill-translate`        | -     | -    | Yes     | N/A                              | Direct translation of fills isn't a typical feature.                          |
# | `fill-translate-anchor` | -     | -    | Yes     | N/A                              | No equivalent; positioning is absolute in matplotlib.                         |
#
#
# | `line-opacity`          | -     | Yes  | -       | `alpha` in `plot`                | Transparency of lines.                                                        |
# | `line-color`            | -     | Yes  | -       | `color` in `plot`                | Color of the line.                                                            |
# | `line-width`            | -     | Yes  | -       | `linewidth` in `plot`            | Width of the line.                                                            |
# | `line-gap-width`        | -     | Yes  | -       | N/A                              | No direct equivalent, but custom line styles can be created.                  |
# | `line-offset`           | -     | Yes  | -       | N/A                              | Direct line offsetting isn't a typical matplotlib feature.                    |
# | `line-blur`             | -     | Yes  | -       | N/A                              | Blurring isn't directly supported in matplotlib.                              |
# | `line-dasharray`        | -     | Yes  | -       | `dashes` in `plot`               | Custom dash patterns for lines.                                               |
# | `line-pattern`          | -     | Yes  | -       | N/A

#
# | `icon-opacity`          | Yes   | -    | -       | `alpha` in `plot`/`scatter`      | Transparency of markers.                                                      |
# | `icon-color`            | Yes   | -    | -       | `markerfacecolor` in `plot`/`scatter` | Color of the marker.    |
# | `icon-halo-color`       | Yes   | -    | -       | N/A                              | No direct equivalent, but edge colors can be manipulated.                     |
# | `icon-halo-width`       | Yes   | -    | -       | `markeredgewidth` in `scatter`   | Width of the marker edge, not exactly a halo but similar concept.             |
# | `text-opacity`          | Yes   | -    | -       | `alpha` in `text`                | Transparency of text annotations.                                             |
# | `text-color`            | Yes   | -    | -       | `color` in `text`                | Color of text annotations.                                                    |
# | `text-halo-color`       | Yes   | -    | -       | N/A                              | No direct equivalent for text halo in matplotlib.                             |
# | `text-halo-width`       | Yes   | -    | -       | N/A                              | No direct equivalent for halo width in matplotlib.


# # Example usage with Point:
geojson_point = {
    'type': 'Point',
    'coordinates': [-115.81, 37.24]
}
#
# # Example usage with MultiPoint:
# geojson_multi_point = {
#     'type': 'MultiPoint',
#     'coordinates': [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]
# }
#
#
# # Example usage with LineString:
# geojson_line_string = {
#     'type': 'LineString',
#     'coordinates': [[8.919, 44.4074], [8.923, 44.4075]]
# }
#
# # Example usage with MultiLineString:
# geojson_multi_line_string = {
#     'type': 'MultiLineString',
#     'coordinates': [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]
# }
#
#
# # Example usage with MultiPolygon:
# geojson_multipolygon = {
#     'type': 'MultiPolygon',
#     'coordinates': [
#         [[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
#         [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]
#     ]
# }
#
#
# # Example usage with Polygon:
# geojson_polygon = {
#     'type': 'Polygon',
#     'coordinates': [
#         [[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],  # Exterior contour
#         [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]  # Hole
#     ]
# }
#
#

#
# | `circle-radius`            | Yes    | -     | -    | -       | `radius` in `Circle`                  | Defines the radius of the circle. Can vary based on a data property.            |
# | `circle-color`             | Yes    | -     | -    | -       | `facecolor` in `Circle`               | Fill color of the circle.                                                        |
# | `circle-blur`              | Yes    | -     | -    | -       | N/A                                   | Blur effect on the circle. Not directly supported in matplotlib.                |
# | `circle-opacity`           | Yes    | -     | -    | -       | `alpha` in `Circle`                   | Transparency of the circle.                                                      |
# | `circle-translate`         | Yes    | -     | -    | -       | N/A                                   | Offset of the circle position, not directly supported in matplotlib.            |
# | `circle-translate-anchor`  | Yes    | -     | -    | -       | N/A                                   | Whether the circle's offset is relative to the map or the viewport.             |
# | `circle-pitch-scale`       | Yes    | -     | -    | -       | N/A                                   | How the circle's radius scales with map pitch.                                  |
# | `circle-pitch-alignment`   | Yes    | -     | -    | -       | N/A                                   | Circle's alignment to the map or viewport when the map is pitched.              |
# | `circle-stroke-width`      | Yes    | -     | -    | -       | `linewidth` in `Circle`               | Width of the circle's stroke.                                                    |
# | `circle-stroke-color`      | Yes    | -     | -    | -       | `edgecolor` in `Circle`               | Color of the circle's stroke.                                                    |


point_sytle = {"cirlce-color": "black", "circle-opacity": 0.7, "circle-radius": 5}
# linestring_style = {"line-opacity" : 1, "line-with": 10, "line-color": "#33B214", "line-dasharray": [6, 2]}
# polygon_style = {"fill-opacity": 0.5, "fill-color": "#FF5733", "fill-outline-color": "#472721"}
#
DrawGeometry(geometry=geojson_point, style=point_sytle).plot()
# DrawGeometry(geometry=geojson_line_string, style=linestring_style).plot()
# DrawGeometry(geometry=geojson_polygon, style=polygon_style).plot()


# TODO add docstring and add in geoformat __init : force_rhr_polygon_coordinates
