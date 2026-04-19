def hotel_cost(num_nights):
    # Calculate total hotel cost
    return num_nights * 50


def plane_cost(city_flight):
    # Return flight cost based on selected city
    if city_flight == "CPT":
        return 2000
    elif city_flight == "JBG":
        return 5000
    else:
        return 1000


def car_rental(rental_days):
    # Calculate car rental cost
    return rental_days * 20


def holiday_cost(num_nights, city_flight, rental_days):
    # Combine all costs to get total holiday cost
    return (
        hotel_cost(num_nights)
        + plane_cost(city_flight)
        + car_rental(rental_days)
    )


# --- User Input ---
print("Available cities: CPT (Cape Town), JBG (Johannesburg)")

city_flight = input("Enter city code: ").upper()
num_nights = int(input("Enter number of nights: "))
rental_days = int(input("Enter number of rental days: "))


# --- Calculate total cost ---
total = holiday_cost(num_nights, city_flight, rental_days)


# --- Output ---
print("\n--- Holiday Details ---")
print(f"City: {city_flight}")
print(f"Number of Nights: {num_nights}")
print(f"Hotel Cost: {hotel_cost(num_nights)}")
print(f"Rental Cost: {car_rental(rental_days)}")
print(f"Plane Cost: {plane_cost(city_flight)}")
print(f"\nTotal Cost: {total}")
