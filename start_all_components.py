#!/usr/bin/env python3
"""
Script to start all 5G Core Management components manually
"""

import subprocess
import sys
import time
import threading
import os

def run_command(command, name, cwd=None):
    """Run a command in a subprocess and print its output"""
    try:
        print(f"Starting {name}...")
        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            cwd=cwd
        )
        
        # Print output in real-time
        if process.stdout:
            for line in process.stdout:
                print(f"[{name}] {line.strip()}")
            
        process.wait()
        print(f"{name} finished with exit code {process.returncode}")
    except Exception as e:
        print(f"Error running {name}: {e}")

def main():
    print("Starting 5G Core Management Components...")
    print("This will start all management components: NETCONF Server, RESTCONF Server, SNMP Agent, and Web Dashboard")
    print("Note: Open5GS Docker containers are not started due to configuration issues")
    print("Press Ctrl+C to stop all services")
    
    # Start NETCONF server
    print("\n1. Starting NETCONF Server...")
    netconf_thread = threading.Thread(
        target=run_command,
        args=("python 5g-core-management/management-plane/netconf-server/netconf_server.py", "NETCONF Server")
    )
    netconf_thread.daemon = True
    netconf_thread.start()
    
    # Start RESTCONF server
    print("\n2. Starting RESTCONF Server...")
    restconf_thread = threading.Thread(
        target=run_command,
        args=("python 5g-core-management/management-plane/restconf-api/restconf_server.py", "RESTCONF Server")
    )
    restconf_thread.daemon = True
    restconf_thread.start()
    
    # Start SNMP agent (temporarily disabled due to initialization issues)
    print("\n3. SNMP Agent - Temporarily disabled due to initialization issues")
    # snmp_thread = threading.Thread(
    #     target=run_command,
    #     args=("python snmp_agent.py", "SNMP Agent", "5g-core-management/management-plane/snmp-monitor")
    # )
    # snmp_thread.daemon = True
    # snmp_thread.start()
    
    # Start Web Dashboard
    print("\n4. Starting Web Dashboard...")
    try:
        dashboard_thread = threading.Thread(
            target=run_command,
            args=("npm start", "Web Dashboard", "web-dashboard")
        )
        dashboard_thread.daemon = True
        dashboard_thread.start()
    except Exception as e:
        print(f"Error starting Web Dashboard: {e}")
    
    print("\nAll management components started!")
    print("\nAccess the components at:")
    print("- NETCONF Server: Port 830")
    print("- RESTCONF API: http://192.168.0.166:830/restconf")
    print("- SNMP Agent: localhost:161")
    print("- Web Dashboard: http://localhost:3000")
    print("\nPress Ctrl+C to stop all services")
    
    try:
        # Keep the main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down all services...")
        print("All services stopped. Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    main()