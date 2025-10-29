# ROBOT BASIC MOVEMENT
import RPi.GPIO as GPIO
from time import sleep

in1 = 23
in2 = 24
in3 = 20
in4 = 21
enA = 25
enB = 12
temp1 = 1

# Setup GPIO mode
GPIO.setmode(GPIO.BCM)

# Front tyres
GPIO.setup(in1, GPIO.OUT)
GPIO.setup(in2, GPIO.OUT)
GPIO.setup(enA, GPIO.OUT)

GPIO.output(in1, GPIO.LOW)
GPIO.output(in2, GPIO.LOW)

# PWM for front
p = GPIO.PWM(enA, 2000)

# Back tyres
GPIO.setup(in3, GPIO.OUT)
GPIO.setup(in4, GPIO.OUT)
GPIO.setup(enB, GPIO.OUT)

GPIO.output(in3, GPIO.LOW)
GPIO.output(in4, GPIO.LOW)

# PWM for back
q = GPIO.PWM(enB, 2000)

p.start(25)
q.start(25)

print("\nThe default speed & direction of motor is LOW & Forward.....")
print("r-run s-stop f-forward b-backward l-low m-medium h-high e-exit\n")

while True:
    x = input("Enter command: ").lower()

    if x == 'r':
        print("run")
        if temp1 == 1:
            GPIO.output(in1, GPIO.HIGH)
            GPIO.output(in3, GPIO.HIGH)
            GPIO.output(in2, GPIO.LOW)
            GPIO.output(in4, GPIO.LOW)
            print("forward")
        else:
            GPIO.output(in1, GPIO.LOW)
            GPIO.output(in3, GPIO.LOW)
            GPIO.output(in2, GPIO.HIGH)
            GPIO.output(in4, GPIO.HIGH)
            print("backward")

    elif x == 's':
        print("stop")
        GPIO.output(in1, GPIO.LOW)
        GPIO.output(in2, GPIO.LOW)
        GPIO.output(in3, GPIO.LOW)
        GPIO.output(in4, GPIO.LOW)

    elif x == 'f':
        print("forward")
        GPIO.output(in1, GPIO.HIGH)
        GPIO.output(in3, GPIO.HIGH)
        GPIO.output(in2, GPIO.LOW)
        GPIO.output(in4, GPIO.LOW)
        temp1 = 1

    elif x == 'b':
        print("backward")
        GPIO.output(in1, GPIO.LOW)
        GPIO.output(in3, GPIO.LOW)
        GPIO.output(in2, GPIO.HIGH)
        GPIO.output(in4, GPIO.HIGH)
        temp1 = 0

    elif x == 'l':
        print("low speed")
        p.ChangeDutyCycle(60)
        q.ChangeDutyCycle(30)

    elif x == 'm':
        print("medium speed")
        p.ChangeDutyCycle(80)
        q.ChangeDutyCycle(40)

    elif x == 'h':
        print("high speed")
        p.ChangeDutyCycle(100)
        q.ChangeDutyCycle(50)

    elif x == 'e':
        GPIO.cleanup()
        print("GPIO Clean up — exiting.")
        break

    else:
        print("<<< wrong input >>>")
        print("Please enter: r, s, f, b, l, m, h, or e")
