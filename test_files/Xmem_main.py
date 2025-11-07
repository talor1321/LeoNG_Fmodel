# This script tests the Xmem class
import sys
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)
from Xmem import Xmem
from Data import Data 

def simple_xmem_test():
    print("--- Testing Xmem ---")
    
    # 1. Initialize the memory
    memory = Xmem()
    print(f"Created memory: {memory}")

    # 2. Create some data to write
    my_data = Data(data_type='int1024', data_decimal=42)
    print(f"Created data to write: {my_data}")

    # 3. Write the data to address 5
    write_address = 5
    memory.Write(write_address, my_data)
    print(f"Wrote data to address {write_address}")

    # 4. Read the data back from address 5
    read_data = memory.Read(write_address)
    print(f"Read back from address {write_address}: {read_data}")

    # 5. Check if the read data matches
    if read_data.data_decimal == 42:
        print("Test PASS: Read data matches written data.")
    else:
        print("Test FAIL: Read data does not match.")

if __name__ == "__main__":
    simple_xmem_test()