import sys
import socket

def print_hostname():
    try:
        hostname = socket.gethostname()
        print(f"Hostname: {hostname}")
        return hostname
    except Exception as e:
        print(f"Error retrieving hostname: {e}")

    


if len(sys.argv) !=2 :
    print("Please provide the file name as an argument.")
    sys.exit(1)


outuput_file = sys.argv[1]

with open(outuput_file, 'w') as file:
    hostname_value = print_hostname()
    file.write(hostname_value)
    print(f"Hostname written to {outuput_file}")