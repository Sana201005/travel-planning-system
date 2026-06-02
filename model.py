def extract_details(user_input):
    user_input = user_input.lower()

    location = None
    days = 3
    interests = []

    locations = ["goa", "manali", "mumbai", "delhi"]

    for city in locations:
        if city in user_input:
            location = city
            break

    for word in user_input.split():
        if word.isdigit():
            days = int(word)

    keywords = [
        "beach",
        "adventure",
        "food",
        "nightlife",
        "mountains"
    ]

    for keyword in keywords:
        if keyword in user_input:
            interests.append(keyword)

    return location, days, interests