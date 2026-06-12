import pandas as pd


def batter_vs_team(deliveries):

    return pd.pivot_table(

        deliveries,

        values="batsman_runs",

        index="batter",

        columns="bowling_team",

        aggfunc="sum",

        fill_value=0

    )


def bowler_vs_team(deliveries):

    return pd.pivot_table(

        deliveries,

        values="is_wicket",

        index="bowler",

        columns="batting_team",

        aggfunc="sum",

        fill_value=0

    )