import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch
import numpy as np
from typing import Dict, List, Union, Any

def plot_geojson_geometry(geojson_geometry: Dict) -> None:
    """
    Plots any supported GeoJSON geometry type, including GeometryCollections.

    Parameters:
    geojson_geometry (Dict): A GeoJSON object representing any geometry type or a GeometryCollection.

    Returns:
    None
    """

    def create_codes(num_points: int) -> List[int]:
        """Creates a list of Path codes for a given number of points in a geometry."""
        return [Path.MOVETO] + [Path.LINETO] * (num_points - 1)

    def plot_point(point_coords: List[float]) -> np.ndarray:
        """Plots a single Point."""
        if not point_coords:  # Check if the list is empty
            return np.array([])
        ax.plot(point_coords[0], point_coords[1], 'ro')  # 'ro' for red dot
        return np.array([point_coords])

    def plot_line_string(line_string_coords: List[float]) -> np.ndarray:
        """Plots a single LineString."""
        if not line_string_coords:  # Check if the list is empty
            return np.array([])
        verts = np.array(line_string_coords)
        codes = create_codes(len(verts))
        path = Path(verts, codes)
        patch = PathPatch(path, edgecolor='blue', lw=2, facecolor='none')
        ax.add_patch(patch)
        return verts

    def process_polygon(polygon_coords: List[List[float]]) -> np.ndarray:
        """Processes the coordinates of a polygon and adds it to the plot."""
        if not polygon_coords or not polygon_coords[0]:  # Check if the list or sublist is empty
            return np.array([])
        exterior_coords = polygon_coords[0]
        verts = np.array(exterior_coords)
        codes = create_codes(len(exterior_coords))

        for interior_coords in polygon_coords[1:]:
            if not interior_coords:  # Check if the hole coordinates are empty
                continue
            interior_coords = interior_coords[::-1]
            verts = np.concatenate([verts, interior_coords])
            codes += create_codes(len(interior_coords))

        path = Path(verts, codes)
        patch = PathPatch(path, facecolor='lightblue', edgecolor='black', lw=2)
        ax.add_patch(patch)
        return verts

    def plot_geometry(geometry: Dict) -> np.ndarray:
        """
        Plots a single geometry based on its type.
        """
        geometry_type = geometry['type']
        if geometry_type in geometry_handlers:
            return geometry_handlers[geometry_type](geometry.get('coordinates', []))
        return np.array([]).reshape(-1,2)

    fig, ax = plt.subplots()
    all_verts = np.array([]).reshape(-1,2)

    geometry_handlers = {
        'Point': plot_point,
        'MultiPoint': lambda coords: np.concatenate([plot_point(pt) for pt in coords]) if coords else np.array([]).reshape(-1,2),
        'LineString': plot_line_string,
        'MultiLineString': lambda coords: np.concatenate([plot_line_string(ls) for ls in coords]) if coords else np.array([]).reshape(-1,2),
        'Polygon': process_polygon,
        'MultiPolygon': lambda coords: np.concatenate([process_polygon(poly) for poly in coords]) if coords else np.array([]).reshape(-1,2),
    }

    if geojson_geometry['type'] == 'GeometryCollection':
        for geometry in geojson_geometry['geometries']:
            all_verts = np.concatenate([all_verts, plot_geometry(geometry)])
    else:
        all_verts = plot_geometry(geojson_geometry)

    if all_verts.size > 0:
        x, y = all_verts[:, 0], all_verts[:, 1]
        x_margin = (np.max(x) - np.min(x)) * 0.1 if np.ptp(x) != 0 else 1
        y_margin = (np.max(y) - np.min(y)) * 0.1 if np.ptp(y) != 0 else 1
        ax.set_xlim(np.min(x) - x_margin, np.max(x) + x_margin)
        ax.set_ylim(np.min(y) - y_margin, np.max(y) + y_margin)
    else:
        ax.set_xlim(-1, 1)
        ax.set_ylim(-1, 1)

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

plot_geojson_geometry(POINT_EMPTY)
plot_geojson_geometry(MULTIPOINT_EMPTY)
plot_geojson_geometry(LINESTRING_EMPTY)
plot_geojson_geometry(MULTILINESTRING_EMPTY)
plot_geojson_geometry(POLYGON_EMPTY)
plot_geojson_geometry(MULTIPOLYGON_EMPTY)
plot_geojson_geometry(POINT)
plot_geojson_geometry(MULTIPOINT)
plot_geojson_geometry(LINESTRING)
plot_geojson_geometry(MULTILINESTRING)
plot_geojson_geometry(MULTIPOLYGON)
plot_geojson_geometry(POLYGON)
plot_geojson_geometry(GEOMETRYCOLLECTION)
plot_geojson_geometry(GEOMETRYCOLLECTION_EMPTY)
plot_geojson_geometry(LINESTRING_loire)
plot_geojson_geometry(LINESTRING_loire_3857)
plot_geojson_geometry(MULTILINESTRING_loire_katsuragawa_river_3857)



# | `fill-antialias`        | -     | -    | Yes     | `antialiased` in `fill`          | Whether to antialias the edges of polygons.                                   |
# | `fill-opacity`          | -     | -    | Yes     | `alpha` in `fill`                | Transparency of polygon fill.                                                 |
# | `fill-color`            | -     | -    | Yes     | `color` in `fill`                | Color of the polygon fill.                                                    |
# | `fill-outline-color`    | -     | -    | Yes     | `edgecolor` in `fill`            | Color of the polygon's edge.                                                  |
# | `fill-pattern`          | -     | -    | Yes     | N/A                              | Filling polygons with patterns isn't directly supported in matplotlib.        |
# | `fill-translate`        | -     | -    | Yes     | N/A                              | Direct translation of fills isn't a typical feature.                          |
# | `fill-translate-anchor` | -     | -    | Yes     | N/A                              | No equivalent; positioning is absolute in matplotlib.                         |



polygon_style = {"fill-opacity": 0.5, "fill-color": "#FF5733", "fill-outline-color": "#472721"}