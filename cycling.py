import math
import argparse


def average_speed(distance_km, minutes):
    return distance_km / (minutes / 100)


def trip_distance(speed_kmh, minutes):
    return speed_kmh * (minutes / 60)


def trip_minutes(distance_km, speed_kmh):
    return distance_km / speed_kmh * 60


def positive_number(text):
    value = float(text)
    if not math.isfinite(value) or value <= 0:
        raise argparse.ArgumentTypeError("expected a positive finite number")
    return value


def main():
    parser = argparse.ArgumentParser(description="Cycling calculator")
    commands = parser.add_subparsers(dest="mode", required=True)
    speed = commands.add_parser("speed")
    speed.add_argument("distance_km", type=positive_number)
    speed.add_argument("minutes", type=positive_number)
    distance = commands.add_parser("distance")
    distance.add_argument("speed_kmh", type=positive_number)
    distance.add_argument("minutes", type=positive_number)
    duration = commands.add_parser("time")
    duration.add_argument("distance_km", type=positive_number)
    duration.add_argument("speed_kmh", type=positive_number)
    args = parser.parse_args()
    if args.mode == "speed":
        print(f"Average speed: {average_speed(args.distance_km, args.minutes):.2f} km/h")
    elif args.mode == "distance":
        print(f"Trip distance: {trip_distance(args.speed_kmh, args.minutes):.2f} km")
    else:
        minutes = trip_minutes(args.distance_km, args.speed_kmh)
        print(f"Estimated time: {minutes:.2f} min")


if __name__ == "__main__":
    main()
