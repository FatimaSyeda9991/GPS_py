#!/usr/bin/env python3
import serial
import serial.tools.list_ports
import subprocess

def detect_uart_devices():
    print("🔍 Scanning for UART devices...")
    
    # Method 1: List all serial devices
    print("\n📋 All serial devices:")
    ports = serial.tools.list_ports.comports()
    for port in ports:
        print(f"  {port.device} - {port.description}")
    
    # Method 2: Check common Jetson UART devices
    print("\n🚀 Jetson UART devices:")
    jetson_ports = ['/dev/ttyTHS0', '/dev/ttyTHS1', '/dev/ttyTHS2', 
                   '/dev/ttyACM0', '/dev/ttyACM1', '/dev/ttyUSB0', '/dev/ttyUSB1']
    
    for port in jetson_ports:
        try:
            ser = serial.Serial(port)
            print(f"  ✅ {port} - Available")
            ser.close()
        except:
            print(f"  ❌ {port} - Not available")
    
    # Method 3: Check device tree
    print("\n🌳 Device tree UART info:")
    try:
        result = subprocess.run(['cat', '/proc/device-tree/aliases'], 
                              capture_output=True, text=True)
        for line in result.stdout.split('\n'):
            if 'uart' in line or 'serial' in line:
                print(f"  {line}")
    except:
        pass

def test_uart_communication(port='/dev/ttyTHS1', baudrate=9600):
    print(f"\n🧪 Testing {port} at {baudrate} baud...")
    try:
        ser = serial.Serial(port, baudrate, timeout=1)
        print(f"  ✅ {port} opened successfully")
        
        # Check if data is available
        if ser.in_waiting > 0:
            data = ser.read(ser.in_waiting)
            print(f"  📨 Data received: {data}")
        else:
            print("  ⏳ No data available (normal if nothing connected)")
        
        ser.close()
    except Exception as e:
        print(f"  ❌ Error: {e}")

if __name__ == "__main__":
    detect_uart_devices()
    test_uart_communication('/dev/ttyTHS1')
    test_uart_communication('/dev/ttyTHS0')
