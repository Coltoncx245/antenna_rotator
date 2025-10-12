from pyorbital.orbital import Orbital
import pyorbital
import datetime as dt

observer_latitude = 35.65466601171107
observer_longitutude = -97.47239743852475
observer_altitude = 0.362

# Use current TLEs from the internet:
orb = Orbital("ISS (ZARYA)")


now = dt.datetime.now(dt.timezone.utc)

# Get normalized position and velocity of the satellite:

orb.get_position(now)

# Get longitude, latitude and altitude of the satellite:

lonlatalt = orb.get_lonlatalt(now)
sat_longitude = lonlatalt[0]
sat_latitude = lonlatalt[1]
sat_altitude = lonlatalt[2]
# print(sat_longitude)

look = pyorbital.orbital.get_observer_look(sat_longitude, sat_latitude, sat_altitude, now, observer_longitutude, observer_latitude, observer_altitude)

look_az = look[0]
look_el = look[1]

print("azimuth: " + str(look_az))
print("elevation: " + str(look_el))
