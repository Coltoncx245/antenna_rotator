#include <Arduino.h>
#include <LCD.h>
#include <LiquidCrystal_I2C.h>
#include <Stepper.h>
#include <AccelStepper.h>

#define motorInterfaceType 1

LiquidCrystal_I2C lcd(0x27, 2, 1, 0, 4, 5, 6, 7, 3, POSITIVE);

const int dirPin = 2;
const int stepPin = 3;
float currentAzimuth = 0;

AccelStepper az_stepper(motorInterfaceType, stepPin, dirPin);


void setup() {
  Serial.begin(9600); 
  lcd.begin(16, 2);
  lcd.home();
  lcd.print("Waiting for data");
  lcd.setCursor(0, 0);

  az_stepper.setMaxSpeed(1000);
  az_stepper.setAcceleration(50);
  az_stepper.setSpeed(200);
}

void loop() {
  if (Serial.available() >= 9) { 
    if (Serial.read() == 0x01) {
      lcd.clear();
      byte buffer[8];
      Serial.readBytes(buffer, 8);  

      float elevation, azimuth;
      memcpy(&elevation, buffer, 4);
      memcpy(&azimuth, buffer + 4, 4);

      currentAzimuth =  azimuth/1.8;

      lcd.print("AZ: ");
      lcd.print(azimuth);
      lcd.setCursor(0, 1);
      lcd.print("EL: ");
      lcd.print(elevation);
      lcd.setCursor(0, 0);

      az_stepper.moveTo(currentAzimuth);
      
      
    }
  }
  az_stepper.run();
}

