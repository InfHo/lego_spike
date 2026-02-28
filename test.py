from hub import port, light_matrix
import runloop
import motor_pair
import random

async def main():
    # Motoren koppeln: linkes Rad = D, rechtes Rad = C
    motor_pair.pair(motor_pair.PAIR_1, port.D, port.C)

    # 10 Mal zufällig bewegen
    for i in range(10):
        light_matrix.write(str(i + 1))
        # Zufällige Lenkung: -100 (links) bis 100 (rechts)
        steering = random.randint(-100, 100)
        # Zufällige Strecke: 1800 bis 3600 Grad (5 bis 10 Umdrehungen)
        degrees = random.randint(1800, 3600)

        await motor_pair.move_for_degrees(motor_pair.PAIR_1, degrees, steering, velocity=1000)

runloop.run(main())
