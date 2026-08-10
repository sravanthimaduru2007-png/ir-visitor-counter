"""
IR Visitor Counter
------------------
A simple Python-based visitor counting system.

E = Visitor Entry
X = Visitor Exit
Q = Quit
"""

visitor_count = 0

print("=" * 45)
print("        IR VISITOR COUNTER")
print("=" * 45)
print("System started successfully.")
print("E - Entry")
print("X - Exit")
print("Q - Quit")
print("=" * 45)

while True:
    sensor_input = input("Enter sensor event: ").strip().upper()

    if sensor_input == "E":
        visitor_count += 1
        print(f"Entry detected!")
        print(f"Current visitors: {visitor_count}")

    elif sensor_input == "X":
        if visitor_count > 0:
            visitor_count -= 1
            print("Exit detected!")
        else:
            print("No visitors inside.")

        print(f"Current visitors: {visitor_count}")

    elif sensor_input == "Q":
        print("\nSystem stopped.")
        print(f"Final visitor count: {visitor_count}")
        break

    else:
        print("Invalid input. Please enter E, X, or Q.")

    print("-" * 45)