from ppadb.client import Client as AdbClient

client = AdbClient(host="127.0.0.1", port=5037)
devices = client.devices()

if devices:
    print("ADB connected to:", devices[0].get_serial_no())
else:
    print("No devices found")
