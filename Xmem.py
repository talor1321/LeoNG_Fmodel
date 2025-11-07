# This file defines the Xmem class, which simulates the main memory.
# It depends on the Data class defined in Data.py
# It now imports its configuration from Configs.py

from Data import Data
# Import all configuration constants from the central config file
from Configs import XMEM_ROWS, XMEM_ROW_TYPE

class Xmem:
    """
    Simulates the main memory (XMEM) of the processor.
    
    It is implemented as an array of Data objects.
    Its configuration (row count and type) is loaded from Configs.py
    """
    
    def __init__(self):
        """
        Initializes the memory.
        Creates an array of Data objects, all initialized to zero,
        based on the imported configuration.
        """
        # Initialize the memory array using the imported configs
        self.memory_array = [Data(data_type=XMEM_ROW_TYPE) for _ in range(XMEM_ROWS)]

    def Read(self, address: int) -> Data:
        """
        Reads a Data object from the specified memory address.
        """
        # Basic bounds checking
        if not (0 <= address < XMEM_ROWS):
            raise IndexError(f"Memory Read Error: Address {address} is out of bounds (0-{XMEM_ROWS-1}).")
            
        return self.memory_array[address]

    def Write(self, address: int, data_to_write: Data):
        """
        Writes a Data object to the specified memory address.
        """
        # Basic bounds checking
        if not (0 <= address < XMEM_ROWS):
            raise IndexError(f"Memory Write Error: Address {address} is out of bounds (0-{XMEM_ROWS-1}).")

        # Type checking to ensure we are only storing Data objects
        if not isinstance(data_to_write, Data):
            raise TypeError(f"Memory Write Error: Must write a Data object, got {type(data_to_write)}.")
            
        # Enforce that memory only stores the configured type
        if data_to_write.data_type != XMEM_ROW_TYPE:
            raise TypeError(f"Memory Write Error: Memory can only store '{XMEM_ROW_TYPE}' objects, got '{data_to_write.data_type}'.")

        self.memory_array[address] = data_to_write
        
    def __repr__(self):
        return f"Xmem(Rows={XMEM_ROWS}, Data_Type='{XMEM_ROW_TYPE}')"

