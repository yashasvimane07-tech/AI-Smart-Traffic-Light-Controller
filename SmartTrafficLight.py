while True:
    print("\n=== Smart Traffic Light Controller ===")

    lane1 = int(input("Vehicles in Lane 1: "))
    lane2 = int(input("Vehicles in Lane 2: "))
    lane3 = int(input("Vehicles in Lane 3: "))
    lane4 = int(input("Vehicles in Lane 4: "))

    lanes = {
        "Lane 1": lane1,
        "Lane 2": lane2,
        "Lane 3": lane3,
        "Lane 4": lane4
    }

    green_lane = max(lanes, key=lanes.get)

    print("\nTraffic Analysis")
    print("-------------------------")

    for lane, count in lanes.items():
        if lane == green_lane:
            print(f"{lane}: {count} vehicles --> GREEN SIGNAL")
        else:
            print(f"{lane}: {count} vehicles --> RED SIGNAL")

    print(f"\nAI Decision: Priority given to {green_lane}")

    choice = input("\nRun another simulation? (yes/no): ").lower()

    if choice != "yes":
        print("\nSystem Stopped.")
        break
