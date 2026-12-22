import argparse


def average_speed(distance_km, minutes):
    return distance_km / (minutes / 60)


def trip_distance(speed_kmh, minutes):
    return speed_kmh * (minutes / 60)


def main():
    parser = argparse.ArgumentParser(description="Cycling calculator")
    commands = parser.add_subparsers(dest="mode", required=True)
    speed = commands.add_parser("speed")
    speed.add_argument("distance_km", type=float)
    speed.add_argument("minutes", type=float)
    distance = commands.add_parser("distance")
    distance.add_argument("speed_kmh", type=float)
    distance.add_argument("minutes", type=float)
    args = parser.parse_args()
    if args.mode == "speed":
        print(f"Average speed: {average_speed(args.distance_km, args.minutes):.2f} km/h")
    else:
        print(f"Trip distance: {trip_distance(args.speed_kmh, args.minutes):.2f} km")


if __name__ == "__main__":
    main()
