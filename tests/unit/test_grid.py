import pytest
from geoformat.geoprocessing.grid.grid import Grid


class TestGrid:

    def setup_grid(self, grid_params):

        return Grid(**grid_params)

    @pytest.mark.parametrize(
        "grid_params, expected_results",
        [
            (
                {
                    "x_mesh_size": 1,
                    "y_mesh_size": 1,
                    "y_nb_mesh": None,
                    "x_nb_mesh": None,
                },
                {
                    "grid_type": "mesh size",
                }
            ),
            (
                {
                    "x_mesh_size": None,
                    "y_mesh_size": None,
                    "y_nb_mesh": 1,
                    "x_nb_mesh": 1,
                },
                {
                    "grid_type": "nb mesh",
                }
            ),
        ]
    )
    def test_deduce_grid_type(self, grid_params, expected_results):

        if "grid_bbox" not in grid_params:
            grid_params["grid_bbox"] = [0, 0, 10, 10]

        print('grid_params', grid_params)
        grid = self.setup_grid(grid_params)

        x_mesh_size = grid_params.get("x_mesh_size", None)
        y_mesh_size = grid_params.get("y_mesh_size", None)
        x_nb_mesh = grid_params.get("x_nb_mesh", None)
        y_nb_mesh = grid_params.get("y_nb_mesh", None)

        grid_type_res = grid._deduce_grid_type(
            x_mesh_size=x_mesh_size,
            y_mesh_size=y_mesh_size,
            x_nb_mesh=x_nb_mesh,
            y_nb_mesh=y_nb_mesh,

        )

        assert grid_type_res == expected_results['grid_type']



    @pytest.mark.parametrize(
        "grid_params, expected_results",
        [
            # test x mesh size
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_mesh_size": 1,
                    "y_mesh_size": 1
                },
                {
                    "_x_mesh_size": 1,
                    "_y_mesh_size": 1,
                    "_x_nb_mesh": 22,
                    "_y_nb_mesh": 22,
                    "_grid_g_id_bbox": (-11, -11, 10, 10),
                }
            ),
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_mesh_size": 1,
                    "y_mesh_size": 1,
                    "x_grid_origin": -10.5,
                    "y_grid_origin": -10.5
                },
                {
                    "_x_mesh_size": 1,
                    "_y_mesh_size": 1,
                    "_x_nb_mesh": 21,
                    "_y_nb_mesh": 21,
                    "_grid_g_id_bbox": (0, 0, 20, 20),
                }
            ),
            # test nb_mesh
            (
                {
                    "grid_bbox": (-10, -10, 10, 10),
                    "x_nb_mesh": 2,
                    "y_nb_mesh": 2
                },
                {
                    "_x_mesh_size": 10.0,
                    "_y_mesh_size": 10.0,
                    "_x_nb_mesh": 2,
                    "_y_nb_mesh": 2,
                    "_grid_g_id_bbox": (-1, -1, 0, 0),
                }
            ),
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_nb_mesh": 2,
                    "y_nb_mesh": 2,
                    "x_grid_origin": -1,
                    "y_grid_origin": 1
                },
                {
                    "_x_mesh_size": 11.5,
                    "_y_mesh_size": 11.5,
                    "_x_nb_mesh": 2,
                    "_y_nb_mesh": 2,
                    "_grid_g_id_bbox": (-1, -1, 0, 0),
                }
            ),
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_nb_mesh": 2,
                    "y_nb_mesh": 2,
                    "x_grid_origin": -9,
                    "y_grid_origin": -9
                },
                {
                    "_x_mesh_size": 19.5,
                    "_y_mesh_size": 19.5,
                    "_x_nb_mesh": 2,
                    "_y_nb_mesh": 2,
                    "_grid_g_id_bbox": (-1, -1, 0, 0),
                }
            ),
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_nb_mesh": 2,
                    "y_nb_mesh": 2,
                    "x_grid_origin": 9,
                    "y_grid_origin": 9
                },
                {
                    "_x_mesh_size": 19.5,
                    "_y_mesh_size": 19.5,
                    "_x_nb_mesh": 2,
                    "_y_nb_mesh": 2,
                    "_grid_g_id_bbox": (-1, -1, 0, 0),
                }
            ),
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_nb_mesh": 2,
                    "y_nb_mesh": 2,
                    "x_grid_origin": -9,
                    "y_grid_origin": 9
                },
                {
                    "_x_mesh_size": 19.5,
                    "_y_mesh_size": 19.5,
                    "_x_nb_mesh": 2,
                    "_y_nb_mesh": 2,
                    "_grid_g_id_bbox": (-1, -1, 0, 0),
                }
            ),
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_nb_mesh": 2,
                    "y_nb_mesh": 2,
                    "x_grid_origin": 9,
                    "y_grid_origin": -9
                },
                {
                    "_x_mesh_size": 19.5,
                    "_y_mesh_size": 19.5,
                    "_x_nb_mesh": 2,
                    "_y_nb_mesh": 2,
                    "_grid_g_id_bbox": (-1, -1, 0, 0),
                }
            ),
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_nb_mesh": 2,
                    "y_nb_mesh": 2,
                    "x_grid_origin": -10.5,
                    "y_grid_origin": -10.5
                },
                {
                    "_x_mesh_size": 10.5,
                    "_y_mesh_size": 10.5,
                    "_x_nb_mesh": 2,
                    "_y_nb_mesh": 2,
                    "_grid_g_id_bbox": (0, 0, 1, 1),
                }
            ),
            (
                {
                    "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
                    "x_nb_mesh": 2,
                    "y_nb_mesh": 2,
                    "x_grid_origin": 0.5,
                    "y_grid_origin": 0.5
                },
                {
                    "_x_mesh_size": 11.0,
                    "_y_mesh_size": 11.0,
                    "_x_nb_mesh": 2,
                    "_y_nb_mesh": 2,
                    "_grid_g_id_bbox": (-1, -1, 0, 0),
                }
            ),
            # (  # Test grid precision
            #         # : Because the origin point is exactly at the center of grid_bbox it is
            #         # impossible to have an odd-number value of nb_mesh
            #     {
            #         "grid_bbox": (-10, -10, 10, 10),
            #         "x_nb_mesh": 3,
            #         "y_nb_mesh": 3,
            #         "x_grid_origin": 0,
            #         "y_grid_origin": 0,
            #         "grid_precision": 2
            #     },
            #     {
            #         "_x_mesh_size": 6.67,
            #         "_y_mesh_size": 6.67,
            #         "_x_nb_mesh": 3,
            #         "_y_nb_mesh": 3,
            #         "_grid_g_id_bbox": (-1, -1, 0, 0),
            #     }
            # ),
            (
                {
                    "grid_bbox": (0, 0, 10, 10),
                    "x_nb_mesh": 3,
                    "y_nb_mesh": 3,
                    "x_grid_origin": 0,
                    "y_grid_origin": 0,
                    "grid_precision": 2
                },
                {
                    "_x_mesh_size": 6.67,
                    "_y_mesh_size": 6.67,
                    "_x_nb_mesh": 3,
                    "_y_nb_mesh": 3,
                    "_grid_g_id_bbox": (0, 0, 2, 2),
                }
            ),
        ]
    )
    def test_define_mesh_size_and_nb_mesh_and_grid_g_id_bbox(self, grid_params, expected_results):

        grid = self.setup_grid(grid_params)

        grid_type = grid._grid_type
        grid_bbox = grid_params.get("grid_bbox")
        x_mesh_size = grid_params.get("x_mesh_size")
        y_mesh_size = grid_params.get("y_mesh_size")
        x_nb_mesh = grid_params.get("x_nb_mesh")
        y_nb_mesh = grid_params.get("y_nb_mesh")
        x_grid_origin = grid_params.get("x_grid_origin", 0.0)
        y_grid_origin = grid_params.get("y_grid_origin", 0.0)
        grid_precision = grid_params.get("grid_precision")

        # execute _define_mesh_size_and_nb_mesh_and_grid_g_id_bbox and get results
        x_mesh_size_res, y_mesh_size_res, x_nb_mesh_res, y_nb_mesh_res, g_id_bbox_res = grid._define_mesh_size_and_nb_mesh_and_grid_g_id_bbox(
            grid_type=grid_type,
            grid_bbox=grid_bbox,
            x_mesh_size=x_mesh_size,
            y_mesh_size=y_mesh_size,
            x_nb_mesh=x_nb_mesh,
            y_nb_mesh=y_nb_mesh,
            x_grid_origin=x_grid_origin,
            y_grid_origin=y_grid_origin,
            grid_precision=grid_precision
        )

        # Assertions
        assert x_mesh_size_res == expected_results["_x_mesh_size"]
        assert y_mesh_size_res == expected_results["_y_mesh_size"]
        assert x_nb_mesh_res == expected_results["_x_nb_mesh"]
        assert y_nb_mesh_res == expected_results["_y_nb_mesh"]
        assert g_id_bbox_res == expected_results["_grid_g_id_bbox"]

    @pytest.mark.parametrize(
        "params, expected_gid_bbox",
        [   # Cas de Test 0
            (
                    {
                        "grid_bbox": (-10, -10, 10, 10),
                        "x_nb_mesh": 3,
                        "y_nb_mesh": 3,
                        "x_grid_origin": 0,
                        "y_grid_origin": 0,
                        "grid_precision": 2
                    },
                    (0, 0, 2, 2)
            ),
            # Cas de Test 1
            (
                    {
                        "grid_bbox": (-10, -10, 10, 10),
                        "x_nb_mesh": 3,
                        "y_nb_mesh": 3,
                        "x_grid_origin": 0,
                        "y_grid_origin": 0,
                        "grid_precision": 2
                    },
                    (-2, -2, 2, 2)
            ),
            # # Cas de Test 2
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_mesh_size": 1,
            #             "y_mesh_size": 1
            #         },
            #         (-11, -11, 10, 10)
            # ),
            # # Cas de Test 3
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_mesh_size": 1,
            #             "y_mesh_size": 1,
            #             "x_grid_origin": -10.5,
            #             "y_grid_origin": -10.5
            #         },
            #         (0, 0, 21, 21)
            # ),
            # # Cas de Test 4
            # (
            #         {
            #             "grid_bbox": (-10, -10, 10, 10),
            #             "x_nb_mesh": 2,
            #             "y_nb_mesh": 2
            #         },
            #         (-1, -1, 1, 1)
            # ),
            # # Cas de Test 5
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_nb_mesh": 2,
            #             "y_nb_mesh": 2,
            #             "x_grid_origin": -1,
            #             "y_grid_origin": 1
            #         },
            #         (-1, -1, 1, 1)  # Ajustez en fonction du résultat réel
            # ),
            # # Cas de Test 6
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_nb_mesh": 2,
            #             "y_nb_mesh": 2,
            #             "x_grid_origin": -9,
            #             "y_grid_origin": -9
            #         },
            #         (-1, -1, 2, 2)  # Ajustez en fonction du résultat réel
            # ),
            # # Cas de Test 7
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_nb_mesh": 2,
            #             "y_nb_mesh": 2,
            #             "x_grid_origin": 9,
            #             "y_grid_origin": 9
            #         },
            #         (-2, -2, 1, 1)  # Ajustez en fonction du résultat réel
            # ),
            # # Cas de Test 8
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_nb_mesh": 2,
            #             "y_nb_mesh": 2,
            #             "x_grid_origin": -9,
            #             "y_grid_origin": 9
            #         },
            #         (-1, -2, 2, 1)  # Ajustez en fonction du résultat réel
            # ),
            # # Cas de Test 9
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_nb_mesh": 2,
            #             "y_nb_mesh": 2,
            #             "x_grid_origin": 9,
            #             "y_grid_origin": -9
            #         },
            #         (-2, -1, 1, 2)  # Ajustez en fonction du résultat réel
            # ),
            # # Cas de Test 10
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_nb_mesh": 2,
            #             "y_nb_mesh": 2,
            #             "x_grid_origin": -10.5,
            #             "y_grid_origin": -10.5
            #         },
            #         (0, 0, 1, 1)
            # ),
            # # Cas de Test 11
            # (
            #         {
            #             "grid_bbox": (-10.50, -10.50, 10.50, 10.50),
            #             "x_nb_mesh": 2,
            #             "y_nb_mesh": 2,
            #             "x_grid_origin": 0.5,
            #             "y_grid_origin": 0.5
            #         },
            #         (-2, -2, 1, 1)  # Ajustez en fonction du résultat réel
            # ),
        ]
    )
    def test_grid_gid_bbox(self, params, expected_gid_bbox):
        g = Grid(**params)
        assert g.grid_g_id_bbox == expected_gid_bbox, f"Échec du test pour les paramètres {params}: {g.grid_g_id_bbox} != {expected_gid_bbox}"


