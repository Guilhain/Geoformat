import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch
import numpy as np
from typing import Dict, List


class DrawGeometry:
    def __init__(self, geometry: Dict):
        self.geometry = geometry
        self.fig, self.ax = plt.subplots()

    def create_codes(self, num_points: int) -> List[int]:
        """Creates a list of Path codes for a given number of points in a geometry."""
        return [Path.MOVETO] + [Path.LINETO] * (num_points - 1)

    def plot_point(self, point_coords: List[float]) -> np.ndarray:
        """Plots a single Point."""
        if not point_coords:  # Check if the list is empty
            return np.array([])
        self.ax.plot(point_coords[0], point_coords[1], 'ro')  # 'ro' for red dot
        return np.array([point_coords])

    def plot_line_string(self, line_string_coords: List[List[float]]) -> np.ndarray:
        """Plots a single LineString."""
        if not line_string_coords:  # Check if the list is empty
            return np.array([])
        verts = np.array(line_string_coords)
        codes = self.create_codes(len(verts))
        path = Path(verts, codes)
        patch = PathPatch(path, edgecolor='blue', lw=2, facecolor='none')
        self.ax.add_patch(patch)
        return verts

    def plot_polygon(self, polygon_coords: List[List[List[float]]]) -> np.ndarray:
        """Processes the coordinates of a polygon and adds it to the plot."""
        if not polygon_coords or not polygon_coords[0]:  # Check if the list or sublist is empty
            return np.array([])
        exterior_coords = polygon_coords[0]
        verts = np.array(exterior_coords)
        codes = self.create_codes(len(exterior_coords))

        for interior_coords in polygon_coords[1:]:
            if not interior_coords:  # Check if the hole coordinates are empty
                continue
            interior_coords = interior_coords[::-1]
            verts = np.concatenate([verts, np.array(interior_coords)])
            codes += self.create_codes(len(interior_coords))

        path = Path(verts, codes)
        patch = PathPatch(path, facecolor='lightblue', edgecolor='black', lw=2)
        self.ax.add_patch(patch)
        return verts

    def plot_geometry(self, geometry: Dict) -> np.ndarray:
        """Plots a single geometry based on its type."""
        geometry_type = geometry['type']
        geometry_handlers = {
            'Point': self.plot_point,
            'MultiPoint': lambda coords: np.concatenate([self.plot_point(pt) for pt in coords]) if coords else np.array(
                []).reshape(-1, 2),
            'LineString': self.plot_line_string,
            'MultiLineString': lambda coords: np.concatenate(
                [self.plot_line_string(ls) for ls in coords]) if coords else np.array([]).reshape(-1, 2),
            'Polygon': self.plot_polygon,
            'MultiPolygon': lambda coords: np.concatenate(
                [self.plot_polygon(poly) for poly in coords]) if coords else np.array([]).reshape(-1, 2),
        }

        if geometry_type in geometry_handlers:
            return geometry_handlers[geometry_type](geometry.get('coordinates', []))

        return np.array([]).reshape(-1, 2)

    def plot(self) -> None:
        """Main method to plot the geometry."""
        all_verts = np.array([]).reshape(-1, 2)

        if self.geometry['type'] == 'GeometryCollection':
            for geometry in self.geometry['geometries']:
                all_verts = np.concatenate([all_verts, self.plot_geometry(geometry)])
        else:
            all_verts = self.plot_geometry(self.geometry)

        if all_verts.size > 0:
            x, y = all_verts[:, 0], all_verts[:, 1]
            x_margin = (np.max(x) - np.min(x)) * 0.1 if np.ptp(x) != 0 else 1
            y_margin = (np.max(y) - np.min(y)) * 0.1 if np.ptp(y) != 0 else 1
            self.ax.set_xlim(np.min(x) - x_margin, np.max(x) + x_margin)
            self.ax.set_ylim(np.min(y) - y_margin, np.max(y) + y_margin)
        else:
            self.ax.set_xlim(-1, 1)
            self.ax.set_ylim(-1, 1)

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
    MULTILINESTRING_loire_katsuragawa_river_3857
)

DrawGeometry(POINT_EMPTY).plot()
DrawGeometry(MULTIPOINT_EMPTY).plot()
DrawGeometry(LINESTRING_EMPTY).plot()
DrawGeometry(MULTILINESTRING_EMPTY).plot()
DrawGeometry(POLYGON_EMPTY).plot()
DrawGeometry(MULTIPOLYGON_EMPTY).plot()
DrawGeometry(POINT).plot()
DrawGeometry(MULTIPOINT).plot()
DrawGeometry(LINESTRING).plot()
DrawGeometry(MULTILINESTRING).plot()
DrawGeometry(MULTIPOLYGON).plot()
DrawGeometry(POLYGON).plot()
DrawGeometry(GEOMETRYCOLLECTION).plot()
DrawGeometry(GEOMETRYCOLLECTION_EMPTY).plot()
DrawGeometry(LINESTRING_loire).plot()
DrawGeometry(LINESTRING_loire_3857).plot()
DrawGeometry(MULTILINESTRING_loire_katsuragawa_river_3857).plot()



# | `fill-antialias`        | -     | -    | Yes     | `antialiased` in `fill`          | Whether to antialias the edges of polygons.                                   |
# | `fill-opacity`          | -     | -    | Yes     | `alpha` in `fill`                | Transparency of polygon fill.                                                 |
# | `fill-color`            | -     | -    | Yes     | `color` in `fill`                | Color of the polygon fill.                                                    |
# | `fill-outline-color`    | -     | -    | Yes     | `edgecolor` in `fill`            | Color of the polygon's edge.                                                  |
# | `fill-pattern`          | -     | -    | Yes     | N/A                              | Filling polygons with patterns isn't directly supported in matplotlib.        |
# | `fill-translate`        | -     | -    | Yes     | N/A                              | Direct translation of fills isn't a typical feature.                          |
# | `fill-translate-anchor` | -     | -    | Yes     | N/A                              | No equivalent; positioning is absolute in matplotlib.                         |



polygon_style = {"fill-opacity": 0.5, "fill-color": "#FF5733", "fill-outline-color": "#472721"}