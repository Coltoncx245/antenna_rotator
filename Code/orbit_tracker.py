from pyorbital.orbital import Orbital
from pyorbital import tlefile
import pyorbital
import datetime as dt
import geocoder
import time
import warnings
import serial
import struct


DELAY_SECONDS = 1

observer_latitude = 35.65466601171107
observer_longitutude = -97.47239743852475
observer_altitude = 0.362


# Establish serial connection
arduino = serial.Serial(port='COM8', baudrate=9600, timeout=.5)
time.sleep(2)


## Use library to get lat/long, but can't get elevation?
# g = geocoder.ip('me')
# print(g.latlng)


# FUNCTION DEFINITIONS

def writeData(azimuth, elevation):
    # write 2-float struct with \0x01 as starting flag, little endian for Arduino Uno architecture
    arduino.write(b"\x01" + struct.pack("<ff", float(elevation), float(azimuth)))

def manualMode():
    while(True):
        azimuth = input("Azimuth (deg): ")
        elevation = input("Elevation (deg): ")
        writeData(azimuth, elevation)
        time.sleep(0.2)

def update():

    now = dt.datetime.now(dt.timezone.utc)
    
    # Get normalized position and velocity of the satellite:
    orb.get_position(now)
    
    # Get longitude, latitude and altitude of the satellite:
    lonlatalt = orb.get_lonlatalt(now)
    sat_longitude = lonlatalt[0]
    sat_latitude = lonlatalt[1]
    sat_altitude = lonlatalt[2]

    look = pyorbital.orbital.get_observer_look(sat_longitude, sat_latitude, sat_altitude, now, observer_longitutude, observer_latitude, observer_altitude)

    look_az = look[0]
    look_el = look[1]


    writeData(look_az, look_el)
    time.sleep(0.2)


    print("azimuth: " + str(look_az))
    print("elevation: " + str(look_el))


# MAIN
mode = input("Manual Mode [Y/N]: ")
if (mode.lower() == "y"):
    manualMode()
else:

    print("Initalizing...\n")
    print("Getting orbital data for ISS (ZARYA)\n")

    orb = Orbital('ISS (ZARYA)', tle_file='satellite_TLEs_11032025.txt')

    print("Tracking\n")

    arduino.reset_input_buffer()

    while(True):
        with warnings.catch_warnings(): 
            warnings.simplefilter("ignore") # suppressing deprecation warning for timezones from datetime.now() in update()
            update()
            time.sleep(DELAY_SECONDS)

