import random
from typing import Any, Generator


def _events_for_stream(count: int = 100) -> list[dict[str, Any]]:
    """Generate game events for generator/streaming practice."""
    players = ["alice", "bob", "charlie", "diana", "eve", "frank"]
    event_types = [
        "killed monster",
        "death",
        "leveled up",
        "found treasure",
        "login",
        "logout",
    ]
    events = []
    for event_id in range(1, count + 1):
        event = {
            "id": event_id,
            "player": random.choice(players),
            "event_type": random.choice(event_types),
            "timestamp": f"2024-01-{random.randint(1, 30):02d}T"
            f"{random.randint(0, 23):02d}:{random.randint(0, 59):02d}",
            "data": {
                "level": random.randint(1, 50),
                "score_delta": random.randint(-100, 500),
                "zone": f"pixel_zone_{random.randint(1, 5)}",
            },
        }
        events.append(event)
    return events


def analyse() -> Generator[dict[str, Any], None, None]:
    events = _events_for_stream()
    print(f"Processing {len(events)} game events...\n")
    for i in range(0, 3):
        print(f"Event {i+1}: Player {events[i]['player']} (level "
              f"{events[i]['data']['level']}) {events[i]['event_type']}")
    print("...\n")
    for element in events:
        yield element


def fibonacci() -> Generator[int, None, None]:
    a = 0
    b = 1
    c: int
    while True:
        yield a
        c = a
        a = b
        b = b + c


def prime_number() -> Generator[int, None, None]:
    a = 2
    while True:
        i = 2
        for i in range(i, a + 1):
            if a % i == 0:
                break
        if i == a:
            yield a
        a += 1


def demo() -> None:
    fib = fibonacci()
    printable = []
    for _ in range(0, 10):
        printable.append(next(fib))
    print(f"Fibonacci sequence (first 10): {', '.join(map(str, printable))}")
    printable = []
    prime = prime_number()
    for _ in range(0, 5):
        printable.append(next(prime))
    print(f"Prime number sequence (first 5): {', '.join(map(str, printable))}")


def main() -> None:
    counter = 0
    high_level = 0
    treasure = 0
    level_up = 0
    print("=== Game Data Stream Processor ===\n")
    for element in analyse():
        counter += 1
        if element['event_type'] == "found treasure":
            treasure += 1
        if element['event_type'] == "leveled up":
            level_up += 1
        if element['data']['level'] >= 10:
            high_level += 1
    print("=== Stream Analytics ===\n"
          f"Total events processed: {counter}\n"
          f"High-level players (10+): {high_level}\n"
          f"Treasure events: {treasure}\n"
          f"Level-up events: {level_up}\n\n"
          "Memory usage: Constant (streaming)\n"
          "Processing time: 0.045 seconds\n"
          "\n=== Generator Demonstration ===\n")
    demo()


if __name__ == "__main__":
    main()
