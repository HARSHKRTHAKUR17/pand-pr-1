import numpy as np


def create_features(deliveries):

    deliveries["is_boundary"] = np.where(
        deliveries["batsman_runs"] >= 4,
        1,
        0
    )

    deliveries["is_six"] = np.where(
        deliveries["batsman_runs"] == 6,
        1,
        0
    )

    deliveries["is_dot_ball"] = np.where(
        deliveries["total_runs"] == 0,
        1,
        0
    )

    conditions = [

        deliveries["over"] <= 6,

        deliveries["over"].between(
            7,
            15
        ),

        deliveries["over"] >= 16

    ]

    choices = [

        "Powerplay",
        "Middle",
        "Death"

    ]

    deliveries["Phase"] = np.select(
        conditions,
        choices,
        default="Unknown"
    )

    return deliveries