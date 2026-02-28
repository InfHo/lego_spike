from hub import port, light_matrix
import runloop
import motor_pair
import motor
import random

async def main():
    # Motoren koppeln: linkes Rad = D, rechtes Rad = C
    motor_pair.pair(motor_pair.PAIR_1, port.D, port.C)

    # Motor E dauerhaft drehen
    motor.run(port.E, 1000)

    for i in range(10):
        light_matrix.write(str(i + 1))

        # Geradeaus fahren
        await motor_pair.move_for_degrees(motor_pair.PAIR_1, 1080, 0, velocity=500)

        # Zufällig links (-100) oder rechts (100) abbiegen
        steering = random.choice([-100, 100])
        await motor_pair.move_for_degrees(motor_pair.PAIR_1, 270, steering, velocity=300)

runloop.run(main())
