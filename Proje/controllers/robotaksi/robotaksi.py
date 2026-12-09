from vehicle import Driver
from controller import Keyboard
import numpy as np
import cv2

driver = Driver()
time_step = int(driver.getBasicTimeStep())

keyboard = driver.getKeyboard()
keyboard.enable(time_step)

camera = driver.getDevice("camera")
camera.enable(time_step)

lidar = driver.getDevice("lidar")
lidar.enable(time_step)

speed = 0.0       # km/h
steering = 0.0    # radyan, sag pozitif

MAX_STEERING = 0.5
SPEED_STEP = 1.0
STEERING_STEP = 0.02
MAX_SPEED = 30.0

while driver.step() != -1:
    raw = camera.getImage()
    frame = np.frombuffer(raw, np.uint8).reshape(
        (camera.getHeight(), camera.getWidth(), 4)
    )
    frame = frame[:, :, :3].copy()
    cv2.imshow("Kamera", frame)
    cv2.waitKey(1)

    ranges = lidar.getRangeImage()
    on_taraf = ranges[len(ranges) // 2 - 20 : len(ranges) // 2 + 20]
    print("en yakin engel:", round(min(on_taraf), 1))

    key = keyboard.getKey()
    if key == Keyboard.UP:
        speed += SPEED_STEP
    elif key == Keyboard.DOWN:
        speed -= SPEED_STEP
    elif key == Keyboard.RIGHT:
        steering += STEERING_STEP
    elif key == Keyboard.LEFT:
        steering -= STEERING_STEP
    else:
        steering *= 0.9

    steering = max(-MAX_STEERING, min(MAX_STEERING, steering))
    speed = max(0.0, min(MAX_SPEED, speed))

    driver.setCruisingSpeed(speed)
    driver.setSteeringAngle(steering)
