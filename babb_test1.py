from hub import port, light_matrix
import runloop
import motor_pair
import motor
import color_sensor
import color
import random

async def main():
    # Motoren koppeln: linkes Rad = D, rechtes Rad = C
    motor_pair.pair(motor_pair.PAIR_1, port.D, port.C)

    # Kurz warten bis Pairing abgeschlossen
    await runloop.sleep_ms(500)

    for i in range(10):
        light_matrix.write(str(i + 1))

        # Farbsensor prüfen (Sensor an Port F)
        erkannte_farbe = color_sensor.color(port.F)
        if erkannte_farbe == color.RED:
            # Motor 1 (Port A) dreht sich eine Umdrehung
            await motor.run_for_degrees(port.A, 360, 500)

        # Geradeaus fahren
        await motor_pair.move_for_degrees(motor_pair.PAIR_1, 1080, 0, velocity=500)

        # Zufällig links (-100) oder rechts (100) abbiegen
        steering = random.choice([-100, 100])
        await motor_pair.move_for_degrees(motor_pair.PAIR_1, 270, steering, velocity=300)

runloop.run(main())
