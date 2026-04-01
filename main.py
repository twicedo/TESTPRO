from devices.end_device import EndDevice
from devices.switch import Switch
from protocol.error_control import ErrorControl

# Create Devices
devices = {
    "A": EndDevice("A"),
    "B": EndDevice("B"),
    "C": EndDevice("C")
}

# Create Switch
switch = Switch("S1")

# Connect all devices
for device in devices.values():
    switch.connect(device)

# Function to display devices
def show_devices():
    print("\nAvailable Devices:")
    for name, dev in devices.items():
        print(f"{name} (MAC: {dev.mac})")

# Main Menu Loop
while True:
    print("\nNETWORK SIMULATOR MENU")
    print("1. Send Data")
    print("2. Sliding Window Protocol")
    print("3. Checksum Test")
    print("4. Show Devices")
    print("5. Sliding Window + Checksum")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # OPTION 1: Send Data
    if choice == "1":
        show_devices()

        sender_name = input("Enter sender device: ").upper()
        receiver_name = input("Enter receiver device: ").upper()

        if sender_name not in devices or receiver_name not in devices:
            print("Invalid device name!")
            continue

        sender = devices[sender_name]
        receiver = devices[receiver_name]

        message = input("Enter message: ")

        sender.send_data(message, receiver.mac, switch)

    # OPTION 2: Sliding Window
    elif choice == "2":
        show_devices()

        sender_name = input("Enter sender device: ").upper()
        receiver_name = input("Enter receiver device: ").upper()

        if sender_name not in devices or receiver_name not in devices:
            print("Invalid device name!")
            continue

        sender = devices[sender_name]
        receiver = devices[receiver_name]

        messages = input("Enter messages (comma separated): ").split(',')
        messages = [msg.strip() for msg in messages]

        window_size = int(input("Enter the size of window"))

        sender.send_sliding_window(messages, receiver.mac, switch, window_size)

    # OPTION 3: Checksum Test
    elif choice == "3":
        show_devices()

        receiver_name = input("Enter device to test: ").upper()

        if receiver_name not in devices:
            print("Invalid device name!")
            continue

        receiver = devices[receiver_name]

        print("\nCorrect Data Test:")
        binary, checksum = ErrorControl.generate_checksum("Hello")
        receiver.receive_data((binary, checksum))

        print("\nCorrupted Data Test:")
        binary_corrupt = binary[:-1] + ('1' if binary[-1] == '0' else '0')
        receiver.receive_data((binary_corrupt, checksum))

    # OPTION 4: Show Devices
    elif choice == "4":
        show_devices()

    elif choice == "5":
        show_devices()

        sender_name = input("Enter sender device: ").upper()
        receiver_name = input("Enter receiver device: ").upper()

        if sender_name not in devices or receiver_name not in devices:
            print("Invalid device name!")
            continue

        sender = devices[sender_name]
        receiver = devices[receiver_name]

        messages = input("Enter messages (comma separated): ").split(',')
        messages = [msg.strip() for msg in messages]

        print(f"\n{sender.name} starting Sliding Window + Checksum Transmission...")

        window_size = int(input("Enter the size of window "))
        
        sender.send_sliding_window(messages, receiver.mac, switch, True, window_size)

    elif choice == "6":
        print("Exiting Network Simulator...")
        break

    else:
        print("Invalid choice! Try again.")