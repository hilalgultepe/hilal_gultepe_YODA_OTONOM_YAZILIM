from vehicle import Driver
from controller import Keyboard

driver = Driver()
time_step = int(driver.getBasicTimeStep())

keyboard = driver.getKeyboard()
keyboard.enable(time_step)

speed = 0.0       # km/h
steering = 0.0    # radyan, sağ pozitif

MAX_STEERING = 0.5
SPEED_STEP = 1.0
STEERING_STEP = 0.02

while driver.step() != -1:
    key = keyboard.getKey()
    if key != -1:
        print("tus:", key, "hiz:", speed)
    if key == Keyboard.UP:
        speed += SPEED_STEP
    elif key == Keyboard.DOWN:
        speed -= SPEED_STEP
    elif key == Keyboard.RIGHT:
        steering += STEERING_STEP
    elif key == Keyboard.LEFT:
        steering -= STEERING_STEP
    else:
        # Tuşa basılmıyorsa direksiyon yavaşça ortaya dönsün
        steering *= 0.9

    steering = max(-MAX_STEERING, min(MAX_STEERING, steering))

    driver.setCruisingSpeed(speed)
    driver.setSteeringAngle(steering)