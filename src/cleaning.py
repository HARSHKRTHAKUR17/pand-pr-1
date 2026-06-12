def clean_data(matches, deliveries):

    matches = matches.drop_duplicates()
    deliveries = deliveries.drop_duplicates()

    return matches, deliveries