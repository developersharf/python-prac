from FlightRadar24 import FlightRadar24API
fr_api = FlightRadar24API()

flights = fr_api.get_flights()  # Returns a list of Flight objects

flight_details = fr_api.get_flight_details(flight)
flight.set_flight_details(flight_details)

print("Flying to", flight.destination_airport_name)