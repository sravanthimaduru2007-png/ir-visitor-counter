# IR Visitor Counter Using Python

## 📌 Project Overview

The IR Visitor Counter is a Python-based project designed to monitor the number of people entering and exiting a room or building.

The system uses the concept of IR sensors to detect visitor entry and exit events. Whenever a person enters, the visitor count increases by one. When a person exits, the count decreases by one.

The current number of visitors is displayed in real time.

## 🎯 Objectives

- To develop an automatic visitor counting system.
- To monitor the number of people inside a room.
- To demonstrate the working principle of IR-based detection.
- To implement visitor counting using Python.
- To reduce the need for manual counting.

## 🛠️ Technologies Used

- Python 3
- IR Sensor Concept
- Console-based interface

## 🔧 Hardware Requirements

For a physical implementation:

- Raspberry Pi or compatible controller
- 2 IR sensors
- Jumper wires
- Breadboard
- Power supply

## 💻 Software Requirements

- Python 3.x
- VS Code, PyCharm, or IDLE

## ⚙️ Working Principle

The system uses two IR sensors:

- **IR Sensor 1:** Detects a person entering.
- **IR Sensor 2:** Detects a person exiting.

The Python program processes the detected events and updates the visitor count.

### Entry

When an entry is detected:

```text
Visitor Count = Visitor Count + 1
```

### Exit

When an exit is detected:

```text
Visitor Count = Visitor Count - 1
```

The visitor count is continuously displayed on the screen.

## 🔄 Algorithm

1. Start the system.
2. Initialize the visitor count to zero.
3. Monitor the IR sensor events.
4. Detect an entry event.
5. Increase the visitor count by one.
6. Detect an exit event.
7. Decrease the visitor count by one.
8. Display the current visitor count.
9. Continue monitoring until the system is stopped.

## 💻 Source Code

The complete Python program is available in:

`ir_visitor_counter.py`

## 📊 Output

### Program Initialization

```text
=============================================
        IR VISITOR COUNTER
=============================================
System started successfully.
E - Entry
X - Exit
Q - Quit
=============================================
```

### Visitor Entry

When an IR sensor detects a visitor entering:

```text
Enter sensor event: E
Entry detected!
Current visitors: 1
```

If another visitor enters:

```text
Enter sensor event: E
Entry detected!
Current visitors: 2
```

### Visitor Exit

When an exit is detected:

```text
Enter sensor event: X
Exit detected!
Current visitors: 1
```

### Complete Sample Output

```text
Enter sensor event: E
Entry detected!
Current visitors: 1

Enter sensor event: E
Entry detected!
Current visitors: 2

Enter sensor event: E
Entry detected!
Current visitors: 3

Enter sensor event: X
Exit detected!
Current visitors: 2

Enter sensor event: E
Entry detected!
Current visitors: 3

Enter sensor event: X
Exit detected!
Current visitors: 2

Enter sensor event: Q

System stopped.
Final visitor count: 2
```

## ✨ Features

- Automatic visitor counting logic
- Entry and exit detection
- Real-time count display
- Prevents the count from becoming negative
- Simple and easy-to-understand Python implementation
- Suitable for educational and prototype applications

## ✅ Advantages

- Reduces manual visitor counting.
- Simple implementation.
- Low-cost hardware can be used.
- Easy to operate.
- Can be extended with additional features.

## 🏢 Applications

- Classrooms
- Libraries
- Offices
- Shopping malls
- Hospitals
- Conference rooms
- Laboratories

## 🚀 Future Enhancements

The project can be further improved by adding:

- Real IR sensor integration with Raspberry Pi.
- LCD/OLED display for showing the visitor count.
- Buzzer alerts.
- Maximum occupancy detection.
- Data logging.
- IoT-based remote monitoring.
- Daily and monthly visitor statistics.

## 🏁 Conclusion

The IR Visitor Counter demonstrates how sensor-based detection can be combined with Python to monitor the number of people entering and exiting a location.

The system provides a simple, efficient, and expandable solution for visitor monitoring. It can be further developed into an IoT-based smart occupancy monitoring system.

## 👩‍💻 Author

**Your Name**

B.Tech – Electronics and Communication Engineering

## 📜 License

This project is intended for educational purposes.