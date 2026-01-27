# Low Earth Orbit (LEO) Satellite Tracking Antenna Rotator

In this project, our aim is to design and build a system which tracks the orbit of a chosen satellite and maintains direct line of sight with an antenna in real time, using cost effective and commercial off-the-shelf (COTS) components. The system takes as it’s input TLE (Two-Line Element) satellite orbital data as well as the user's current position, and utilizes that data to compute the azimuth and elevation between the satellite position and current position on the Earth. An azimuth/elevation rotator is designed to support and rotate a dual-band VHF/UHF Yagi antenna in accordance with the calculated azimuth and elevation data. 

This project was initially developed as the final design project for ENGR 4803: Mechatronics and Lab at the University of Central Oklahoma, but the project members have continued it's development beyond the course.

## Project Members

**Colton Cox:** ccox60@uco.edu 

**Joshua Henstock:** jhenstock@uco.edu

> [!Warning]  
> **This project is a work in progress and in an incomplete state.** Files may be incomplete or missing. If you have any questions about the project, please feel free to contact the project members listed above.

## Software

The algorithm used to translate the target satellite TLE and current position to azimuth and elevation rotation is developed in Python, primarily utilizing the [pyorbital](https://github.com/pytroll/pyorbital) library. The [geocoder](https://github.com/DenisCarriere/geocoder) library is also utilized for detecting the user's current position. Azimuth and elevation rotation values are transmitted to the an Arduino Uno microcontroller from a PC running the python software via USB Serial.

Control of the azimuth/elevation stepper motors is developed in C for use on the Arduino Uno. The [AccelStepper](https://github.com/waspinator/AccelStepper) library is used primarily for driving the motors. The included Liquid Crystal I2C library is utilized for displaying relevant data on an LCD screen. 

## Electronics

The system's electrical schematic is included as KiCad project files. Two DRV8825 stepper motor driver modules are used to control two Nema17 bipolar stepper motors for azimuth and elevation rotation. An Arduino Uno R3 is used to control the stepper motors, as well as display relevant data via an LCD screen with an I2C adapter module. 

## Mechanical Components

Solidworks files of the entire assembly as well as each individual part are included in the repository. A majority of the mechanical components used are 3D printed using Elegoo PLA. The baseplate was waterjet cut from 1/8" aluminum, and the main stand assembly built from aluminum V-slot linear rail. 


## Future Improvements

- In its current state, the azimuth rotator does not function as intended, so it is excluded from most of the code. A redesign is necessary, most likely moving the azimuth rotator up from the baseplate and closer to the antenna. However, effort must be made to reduce electromagnetic interference at the antenna, so proper shielding for both motors should be added.
- Step loss is an ever-present issue when utilizing stepper motors, and in it's current iteration the system is in an open-loop configuration. Adding a feedback mechanism like encoders or sensors to measure the angles of the antenna will drastically improve system performance.

## Images, Schematics and Diagrams
<img width="1203" height="867" alt="image" src="https://github.com/user-attachments/assets/a049e19b-1b41-481b-8148-759579f488fe" />
<img width="1687" height="725" alt="Screenshot 2025-11-09 083155" src="https://github.com/user-attachments/assets/14ccdf3f-ef03-4c0f-80e4-4a604f808418" />
<img width="1567" height="1203" alt="image" src="https://github.com/user-attachments/assets/4614d994-018d-48e2-93d9-f78110291e24" />
<img width="640" height="531" alt="image" src="https://github.com/user-attachments/assets/aef24a81-84f3-471b-b45e-dd5ef41a7be1" />
<img width="633" height="532" alt="image" src="https://github.com/user-attachments/assets/c46697b1-700e-4d49-b13d-e0001528d6da" />


