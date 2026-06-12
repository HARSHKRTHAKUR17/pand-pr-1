def phase_analysis(deliveries):

    return (
        deliveries
        .groupby("Phase")
        ["total_runs"]
        .mean()
    )


def death_over_specialists(deliveries):

    death = deliveries[
        deliveries["Phase"] == "Death"
    ]

    return (
        death
        .groupby("bowler")
        ["is_wicket"]
        .sum()
        .sort_values(
            ascending=False
        )
    )


def team_strength_index(deliveries):

    team_strength = (

        deliveries

        .groupby(
            "batting_team"
        )

        .agg({

            "total_runs": "sum",

            "is_boundary": "sum",

            "is_six": "sum"

        })

    )

    team_strength["Strength"] = (

        team_strength["total_runs"]

        +
        team_strength["is_boundary"] * 2

        +
        team_strength["is_six"] * 4

    )

    return team_strength.sort_values(
        by="Strength",
        ascending=False
    )