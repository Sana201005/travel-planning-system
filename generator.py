from data import places_data

def generate_itinerary(location, days, interests):
    itinerary = []

    if location not in places_data:
        return [{"day": 1, "activities": ["Location not found"]}]

    data = places_data[location]

    for day in range(days):
        activities = []

        for interest in interests:
            if interest in data:
                for item in data[interest]:
                    activities.append(f"{interest.capitalize()}: {item}")

        if not activities:
            activities.append("Explore local attractions")

        itinerary.append({
            "day": day + 1,
            "activities": activities
        })

    return itinerary