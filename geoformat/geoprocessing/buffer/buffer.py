import math
import matplotlib.pyplot as plt

import geoformat

from geoformat.conversion.coordinates_conversion import separate_coordinates_dimensions


def plot_geolayer(geolayer):
    """ """
    geolayer = geoformat.multi_geometry_to_single_geometry_geolayer(geolayer=geolayer)


    fig, ax = plt.subplots()
    ax.set_aspect("equal")


    for i_feat, feature in geolayer["features"].items():
        geom = feature.get("geometry", [])
        if geom:
            if geom["type"] == "Point":
                ax.plot(*separate_coordinates_dimensions(geom["coordinates"]), "o")
            elif geom["type"] in ["LineString"]:
                ax.plot(*geom.xy, label=geom["type"])
            elif geom["type"] in ["Polygon"]:

                # ax.plot(*geom.exterior.xy, label=geom.type)
                # for interior in geom.interiors:
                #     ax.plot(*interior.xy, label=f"{geom.type} interior")
                for ring in geom["coordinates"]:
                    ax.plot(*separate_coordinates_dimensions(ring), label="Polygon")

    plt.legend()
    plt.show()


def circle_vertex(vertex, radius, nb_vertex):
    for i in range(nb_vertex):
        theta = 2 * math.pi * i / nb_vertex
        x = vertex[0] + radius * math.cos(theta)
        y = vertex[1] + radius * math.sin(theta)
        yield [x, y]


def vertex_buffer_coordinates(vertex, radius, nb_vertex):
    """"""
    coordinates = [
        tmp_vertex
        for tmp_vertex in circle_vertex(
            vertex=vertex, radius=radius, nb_vertex=nb_vertex
        )
    ]
    coordinates = coordinates + [coordinates[0]]
    return coordinates


def buffer(geometry, radius, nb_vertex=32):

    return_geometry = {"type": "Polygon", "coordinates": None}
    if geometry["type"] == "Point":
        vertex = geometry["coordinates"]
        return_geometry["coordinates"] = [
            vertex_buffer_coordinates(vertex=vertex, radius=radius, nb_vertex=nb_vertex)
        ]

    return return_geometry


if __name__ == "__main__":

    def shapely_vertex_buffer(vertex, radius):
        from shapely.geometry import Point, mapping

        # Create a point at (0, 0)
        vertex = Point(*vertex)

        # Create the buffer around our vertex
        buffered_vertex = vertex.buffer(radius)

        return mapping(buffered_vertex)

    def geopandas_vertex_buffer(vertex, radius):
        import geopandas as gpd
        from shapely.geometry import Point

        # Création d'un point (vertex)
        point = Point(*vertex)

        # Création d'un GeoDataFrame contenant ce point
        gdf = gpd.GeoDataFrame({"id": [1]}, geometry=[point])

        buffer = gdf.buffer(radius)

        return eval(buffer.to_json())["features"][0]["geometry"]

    def postgis_execute_query(host, dbname, user, password, port, query):
        import psycopg2

        # Chaîne de connexion
        conn_string = f"dbname='{dbname}' user='{user}' password='{password}' host='{host}' port='{port}'"
        conn, result = None, None
        try:
            # Connexion à la base de données
            conn = psycopg2.connect(conn_string)

            # Création d'un curseur
            cursor = conn.cursor()

            # Définition de la requête SQL
            sql_query = query

            # Exécution de la requête
            cursor.execute(sql_query)

            # Récupération du résultat
            result = cursor.fetchone()

        except (Exception, psycopg2.DatabaseError) as error:
            raise Exception(f"Error on request : {error}")
        finally:
            if conn is not None:
                conn.close()

        return result

    def postgis_vertex_buffer(vertex, radius):
        query = f"SELECT ST_AsGeoJSON(ST_Buffer(ST_MakePoint({vertex[0]}, {vertex[1]}), {radius}));"
        postgis_buffer = postgis_execute_query(
            host="localhost",
            dbname="postgres",
            user="postgres",
            password="postgres",
            port="5434",
            query=query,
        )

        return eval(postgis_buffer[0])

    def geoformat_vertex_buffer(vertex, radius):
        return buffer(
            geometry={"type": "Point", "coordinates": list(vertex)}, radius=radius
        )

    def ogr_vertex_buffer(vertex, radius):
        from osgeo import ogr

        geojson_pt = f'{{"type": "Point", "coordinates": [{vertex[0]}, {vertex[1]}]}}'
        pt = ogr.CreateGeometryFromJson(geojson_pt)
        pt_buffer = pt.Buffer(radius)

        return eval(pt_buffer.ExportToJson())

    vertex = (0, 0)
    radius = 1
    # SHAPELY
    shapely_buffer = shapely_vertex_buffer(vertex=vertex, radius=radius)
    # GEOPANDAS
    geopandas_buffer = geopandas_vertex_buffer(vertex=vertex, radius=radius)
    # OGR
    ogr_buffer = ogr_vertex_buffer(vertex=vertex, radius=radius)
    # postgis
    postgis_buffer = postgis_vertex_buffer(vertex=vertex, radius=radius)
    # geoformat
    geoformat_buffer = geoformat_vertex_buffer(vertex=vertex, radius=radius)

    print("shapely", len(shapely_buffer["coordinates"][0]), shapely_buffer)
    print("geopandas", len(geopandas_buffer["coordinates"][0]), geopandas_buffer)
    print("ogr", len(ogr_buffer["coordinates"][0]), ogr_buffer)
    print("postgis", len(postgis_buffer["coordinates"][0]), postgis_buffer)
    print("geoformat", len(geoformat_buffer["coordinates"][0]), geoformat_buffer)

    feature_list = [{"geometry": {"type": "Point", "coordinates": [vertex[0], vertex[1]]}}]
    feature_list = [{"geometry": geoformat_buffer}]



