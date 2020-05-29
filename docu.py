import geoformat

feature_a = {
    "geometry": {
        "type": "LineString",
        "coordinates": [
            [200.0, 1200.0],
            [200.0, 1000.0],
            [700.0, 1000.0],
            [900.0, 900.0],
            [900.0, 400.0],
            [1200.0, 200.0],
            [1500.0, 200.0],
        ],
    },
    "attributes": {"id": "A", "color": "#d7191c"},
}

feature_b = {
    "geometry": {
        "type": "MultiLineString",
        "coordinates": [
            [[700.0, 1500.0], [900.0, 1200.0]],
            [[1100.0, 1500.0], [900.0, 1200.0], [900.0, 0.0]],
        ],
    }
}


geolayer = {
    "metadata": {
        "name": "ligne de metro",
        "fields": {
            "id": {"type": 4, "width": 1, "precision": 0},
            "color": {"type": 4, "width": 7, "precision": 0},
        },
        "geometry_ref": {"type": ["linestring", "multilinestring"], "crs": 3857},
    },
    "features": {"0": feature_a, "1": feature_b},
}

geocontainer = {"layers": {"ligne de metro": geolayer}}

print(geocontainer)

geoformat.geocontainer_to_ogr_format(
    geocontainer, "/home/gaverlant/PycharmProjects/GAV/Geoformat/", "geojson"
)


{
    "layers": {
        "ligne de metro": {
            "metadata": {
                "name": "ligne de metro",
                "fields": {
                    "id": {"type": 4, "width": 1, "precision": 0},
                    "color": {"type": 4, "width": 7, "precision": 0},
                },
                "geometry_ref": {
                    "type": ["linestring", "multilinestring"],
                    "crs": 3857,
                },
            },
            "features": {
                "0": {
                    "geometry": {
                        "type": "LineString",
                        "coordinates": [
                            [200.0, 1200.0],
                            [200.0, 1000.0],
                            [700.0, 1000.0],
                            [900.0, 900.0],
                            [900.0, 400.0],
                            [1200.0, 200.0],
                            [1500.0, 200.0],
                        ],
                    },
                    "attributes": {"id": "A", "color": "#d7191c"},
                },
                "1": {
                    "geometry": {
                        "type": "MultiLineString",
                        "coordinates": [
                            [[700.0, 1500.0], [900.0, 1200.0]],
                            [[1100.0, 1500.0], [900.0, 1200.0], [900.0, 0.0]],
                        ],
                    }
                },
            },
        }
    }
}
