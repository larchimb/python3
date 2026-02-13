from typing import Any


def list_comprehension(datas: dict[str, Any]) -> None:
    high_score = [
        name for name in datas.keys() if datas[name]["total_score"] > 2000
    ]
    score_doubled = [
        data["total_score"] * 2
        for name, data in datas.items()
        if data["total_score"] < 2000
    ]
    active_players = [
        name for name in datas.keys() if datas[name]["sessions_played"] > 40
    ]
    print(
        "\n=== List Comprehension Examples ===\n"
        f"High scorers (>2000): {high_score}\n"
        f"Scores doubled: {score_doubled}\n"
        f"Active players: {active_players}\n"
    )


def dict_comprehension(datas: dict[str, Any]) -> None:
    player_score = {player: datas[player]["total_score"] for player in datas}
    score_cat = {
        "high": sum(
            1 for name, data in datas.items() if data["total_score"] >= 4000
        ),
        "medium": sum(
            1 for name, data in datas.items()
            if (data["total_score"] < 4000) and data["total_score"] >= 2000
        ),
        "low": sum(
            1 for name, data in datas.items() if data["total_score"] < 2000
        ),
    }
    achievement = {
        player: datas[player]["achievements_count"] for player in datas
    }
    print(
        "\n=== Dict Comprehension Examples ===\n"
        f"Player scores: {player_score}\n"
        f"Score categories: {score_cat}\n"
        f"Achievement counts: {achievement}\n"
    )


def set_comprehension(datas: dict[str, Any]) -> None:
    unique_player = set([session["player"] for session in datas["sessions"]])
    active_regions = set([session["region"] for session in datas["sessions"]])
    player_rare = {
        name: set(data["achievements"])
        for name, data in datas["players"].items()
    }
    alice = player_rare["alice"]
    bob = player_rare["bob"]
    charlie = player_rare["charlie"]
    alice_rare = alice.difference(bob).difference(charlie)
    charlie_rare = charlie.difference(alice).difference(bob)
    bob_rare = bob.difference(alice).difference(charlie)
    rare = alice_rare.union(bob_rare).union(charlie_rare)
    print(
        "\n=== Set Comprehension Examples ===\n"
        f"Unique players: {unique_player}\n"
        f"Unique achievements: {rare}\n"
        f"Active regions: {active_regions}\n"
    )

    scores = [score["score"] for score in datas["sessions"]]
    average = sum(scores) / len(scores)
    best = [
        session
        for session in datas["sessions"]
        if session["score"] == max(scores)
    ]
    print(
        "\n=== Set Comprehension Examples ===\n"
        f"Total players: {len(unique_player)}\n"
        f"Total unique achievements: {len(rare)}\n"
        f"Average score: {average}\n"
        f"Top performer: {best[0]['player']} ({best[0]['score']} points, "
        f"{len(datas['players'][best[0]['player']]['achievements'])}"
        " achievements)"
    )


def main() -> None:

    datas = {
        "players": {
            "alice": {
                "level": 41,
                "total_score": 2824,
                "sessions_played": 13,
                "favorite_mode": "ranked",
                "achievements_count": 5,
                "achievements": [
                    "treasure_seeker",
                    "level_master",
                ],
            },
            "bob": {
                "level": 7,
                "total_score": 1355,
                "sessions_played": 21,
                "favorite_mode": "ranked",
                "achievements_count": 7,
                "achievements": ["first_blood", "explorer"],
            },
            "charlie": {
                "level": 14,
                "total_score": 1645,
                "sessions_played": 74,
                "favorite_mode": "ranked",
                "achievements_count": 1,
                "achievements": [
                    "combo_king",
                    "level_master",
                    "treasure_seeker",
                ],
            },
            "diana": {
                "level": 38,
                "total_score": 5557,
                "sessions_played": 10,
                "favorite_mode": "casual",
                "achievements_count": 7,
                "achievements": [
                    "boss_hunter",
                    "level_master",
                    "combo_king",
                    "speed_runner",
                ],
            },
            "eve": {
                "level": 7,
                "total_score": 2519,
                "sessions_played": 58,
                "favorite_mode": "casual",
                "achievements_count": 6,
                "achievements": [
                    "boss_hunter",
                    "combo_king",
                    "first_blood",
                    "treasure_seeker",
                ],
            },
            "frank": {
                "level": 35,
                "total_score": 3045,
                "sessions_played": 58,
                "favorite_mode": "casual",
                "achievements_count": 5,
                "achievements": [
                    "treasure_seeker",
                    "pixel_perfect",
                    "first_blood",
                    "combo_king",
                ],
            },
        },
        "sessions": [
            {
                "player": "frank",
                "duration_minutes": 34,
                "score": 1285,
                "mode": "casual",
                "completed": True,
                "region": "north",
            },
            {
                "player": "diana",
                "duration_minutes": 40,
                "score": 1957,
                "mode": "ranked",
                "completed": False,
                "region": "south",
            },
            {
                "player": "charlie",
                "duration_minutes": 50,
                "score": 958,
                "mode": "ranked",
                "completed": False,
                "region": "north",
            },
            {
                "player": "eve",
                "duration_minutes": 86,
                "score": 800,
                "mode": "ranked",
                "completed": True,
                "region": "south",
            },
            {
                "player": "diana",
                "duration_minutes": 53,
                "score": 1205,
                "mode": "ranked",
                "completed": True,
                "region": "west",
            },
            {
                "player": "alice",
                "duration_minutes": 34,
                "score": 231,
                "mode": "competitive",
                "completed": False,
                "region": "west",
            },
            {
                "player": "alice",
                "duration_minutes": 32,
                "score": 2423,
                "mode": "ranked",
                "completed": False,
                "region": "south",
            },
            {
                "player": "frank",
                "duration_minutes": 68,
                "score": 1720,
                "mode": "ranked",
                "completed": False,
                "region": "south",
            },
            {
                "player": "charlie",
                "duration_minutes": 22,
                "score": 1110,
                "mode": "ranked",
                "completed": False,
                "region": "central",
            },
            {
                "player": "diana",
                "duration_minutes": 119,
                "score": 2490,
                "mode": "competitive",
                "completed": False,
                "region": "south",
            },
            {
                "player": "bob",
                "duration_minutes": 70,
                "score": 2121,
                "mode": "casual",
                "completed": True,
                "region": "north",
            },
            {
                "player": "bob",
                "duration_minutes": 85,
                "score": 755,
                "mode": "ranked",
                "completed": False,
                "region": "central",
            },
            {
                "player": "alice",
                "duration_minutes": 54,
                "score": 1663,
                "mode": "ranked",
                "completed": False,
                "region": "central",
            },
            {
                "player": "charlie",
                "duration_minutes": 75,
                "score": 147,
                "mode": "ranked",
                "completed": True,
                "region": "central",
            },
            {
                "player": "charlie",
                "duration_minutes": 103,
                "score": 2725,
                "mode": "competitive",
                "completed": True,
                "region": "west",
            },
            {
                "player": "diana",
                "duration_minutes": 25,
                "score": 1958,
                "mode": "casual",
                "completed": False,
                "region": "central",
            },
            {
                "player": "bob",
                "duration_minutes": 69,
                "score": 535,
                "mode": "ranked",
                "completed": False,
                "region": "central",
            },
            {
                "player": "eve",
                "duration_minutes": 30,
                "score": 726,
                "mode": "competitive",
                "completed": True,
                "region": "central",
            },
            {
                "player": "eve",
                "duration_minutes": 5,
                "score": 2553,
                "mode": "competitive",
                "completed": False,
                "region": "north",
            },
            {
                "player": "alice",
                "duration_minutes": 51,
                "score": 1359,
                "mode": "casual",
                "completed": True,
                "region": "south",
            },
            {
                "player": "eve",
                "duration_minutes": 15,
                "score": 450,
                "mode": "ranked",
                "completed": False,
                "region": "north",
            },
            {
                "player": "eve",
                "duration_minutes": 103,
                "score": 615,
                "mode": "casual",
                "completed": False,
                "region": "central",
            },
            {
                "player": "bob",
                "duration_minutes": 38,
                "score": 2261,
                "mode": "ranked",
                "completed": False,
                "region": "south",
            },
            {
                "player": "eve",
                "duration_minutes": 101,
                "score": 2925,
                "mode": "casual",
                "completed": False,
                "region": "east",
            },
            {
                "player": "frank",
                "duration_minutes": 88,
                "score": 1629,
                "mode": "competitive",
                "completed": False,
                "region": "north",
            },
            {
                "player": "bob",
                "duration_minutes": 33,
                "score": 362,
                "mode": "competitive",
                "completed": True,
                "region": "central",
            },
            {
                "player": "eve",
                "duration_minutes": 34,
                "score": 2510,
                "mode": "casual",
                "completed": True,
                "region": "north",
            },
            {
                "player": "frank",
                "duration_minutes": 85,
                "score": 341,
                "mode": "casual",
                "completed": True,
                "region": "north",
            },
            {
                "player": "charlie",
                "duration_minutes": 14,
                "score": 2205,
                "mode": "casual",
                "completed": False,
                "region": "east",
            },
            {
                "player": "bob",
                "duration_minutes": 74,
                "score": 641,
                "mode": "ranked",
                "completed": False,
                "region": "south",
            },
        ],
        "game_modes": ["casual", "competitive", "ranked"],
        "achievements": [
            "first_blood",
            "level_master",
            "speed_runner",
            "treasure_seeker",
            "boss_hunter",
            "pixel_perfect",
            "combo_king",
            "explorer",
        ],
    }

    print("=== Game Analytics Dashboard ===")
    list_comprehension(datas["players"])
    dict_comprehension(datas["players"])
    set_comprehension(datas)


if __name__ == "__main__":
    main()
