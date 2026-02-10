import math
import sys


def parse_coordinate(data: str) -> None:
        try:
            x, y, z = [int(element) for element in data.split(",")]
            coords = (x, y, z)
            print(f"Parsing coordinates :\"{data}\"\n"
                  f"Parsed position: {coords}")
            calculate_distance((0, 0, 0), coords)
            unpack_tuple(coords)
        except ValueError as e:
            print(f"Error parsing coordonates: {e}\n"
              f"Error details - Type: ValueError, Args : (\"{e}\"),")
            return



def create_position(x: str, y: str, z: str) -> None:
    try:
        coords = (int(x), int(y), int(z))
        print(f"Position created: ({x}, {y}, {z})")
        calculate_distance((0, 0, 0), coords)
        unpack_tuple(coords)
    except ValueError as e:
        print(f"Error parsing coordonates: {e}\n"
              f"Error details - Type: ValueError, Args : (\"{e}\"),")
        return


def calculate_distance(p1: tuple[int, int, int],
                       p2: tuple[int, int, int]) -> None:
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance between {p1} and {p2}: {distance:.2f}")


def unpack_tuple(data: tuple[int, int, int]) -> None:
    x, y, z = data
    print("\nUnpacking demonstration:\n"
          f"Player at x ={x}, y={y}, z={z}\n"
          f"Coordinates: X={x}, Y={y}, Z={z}")


def main():
    print("=== Game Coordinate System ===\n")
    if len(sys.argv) == 2:
        parse_coordinate(sys.argv[1])
    elif len(sys.argv) == 4:
        create_position(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        print("You need to enter 3 integers or \"number1,number2,number3\"")

if __name__ == "__main__":
    main()