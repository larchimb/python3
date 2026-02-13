def comparaison(player1: set[str], name1: str,
                player2: set[str], name2: str) -> None:
    common = player1.intersection(player2)
    print(f"{name1} vs {name2} common: {common}")
    print(f"{name1} unique: {player1.difference(player2)}")
    print(f"{name2} unique: {player2.difference(player1)}")


def analytics(alice: set[str], bob: set[str], charlie: set[str]) -> None:
    all_unique = alice.union(bob).union(charlie)
    print("\n=== Achievements analytics ===\n"
          f"All unique achievements: {all_unique}\n"
          f"Total unique achievements: {len(all_unique)}\n")
    common = alice.intersection(bob).intersection(charlie)
    alice_rare = alice.difference(bob).difference(charlie)
    bob_rare = bob.difference(alice).difference(charlie)
    charlie_rare = charlie.difference(alice).difference(bob)
    rare = alice_rare.union(bob_rare).union(charlie_rare)
    print(f"Common to all players: {common}\n"
          f"Rare achievements (1 player): {rare}\n")
    comparaison(alice, "Alice", bob, "Bob")


def main() -> None:
    alice_achievements = {'first_kill', 'level_10', 'treasure_hunter',
                          'speed_demon'}
    bob_achievements = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
    charlie_achievements = {'level_10', 'treasure_hunter',
                            'boss_slayer', 'speed_demon', 'perfectionist'}
    print("=== Achievement Tracker System ===\n")
    print(f"Player alice achievements: {alice_achievements}")
    print(f"Player bob achievements: {bob_achievements}")
    print(f"Player charlie achievements: {charlie_achievements}")
    analytics(alice_achievements, bob_achievements, charlie_achievements)


if __name__ == "__main__":
    main()
