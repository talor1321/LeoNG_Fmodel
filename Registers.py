# This file defines the Registers class.
# It holds the three register banks (GP, LR, CR) and
# provides simple read/write accessors.
#
# It now imports its configuration from Configs.py

from Data import Data # Import the Data class
# Import all configuration constants
from Configs import (
    GP_REG_COUNT, LR_REG_COUNT, CR_REG_COUNT,
    GP_REG_TYPE, LR_REG_TYPE, CR_REG_TYPE
)

class Registers:
    """
    Simulates the processor's three register files (GP, LR, CR).
    Each register is an instance of the Data class.
    Configuration (count, types) is loaded from Configs.py
    """
    
    def __init__(self):
        """
        Initializes the three register banks based on imported configs.
        """
        # 1. GPRegs: Use configured count and type
        self.GPRegs = [Data(data_type=GP_REG_TYPE) for _ in range(GP_REG_COUNT)]
        
        # 2. LRRegs: Use configured count and type
        self.LRRegs = [Data(data_type=LR_REG_TYPE) for _ in range(LR_REG_COUNT)]
        
        # 3. CRRegs: Use configured count and type
        self.CRRegs = [Data(data_type=CR_REG_TYPE) for _ in range(CR_REG_COUNT)]

    # --- General Purpose Register (GP) Methods ---

    def Read_GP(self, index: int) -> Data:
        """Reads a Data object from the GP register file."""
        if not (0 <= index < GP_REG_COUNT):
            raise IndexError(f"GP Register Error: Index {index} is out of bounds (0-{GP_REG_COUNT-1}).")
        return self.GPRegs[index]

    def Write_GP(self, index: int, value: Data):
        """Writes a Data object to the GP register file."""
        if not (0 <= index < GP_REG_COUNT):
            raise IndexError(f"GP Register Error: Index {index} is out of bounds (0-{GP_REG_COUNT-1}).")
        if not isinstance(value, Data) or value.data_type != GP_REG_TYPE:
            raise TypeError(f"GP Register Error: Must write a Data object of type '{GP_REG_TYPE}', got '{value.data_type if isinstance(value, Data) else type(value)}'.")
        self.GPRegs[index] = value

    # --- Low-Range Register (LR) Methods ---

    def Read_LR(self, index: int) -> Data:
        """Reads a Data object from the LR register file."""
        if not (0 <= index < LR_REG_COUNT):
            raise IndexError(f"LR Register Error: Index {index} is out of bounds (0-{LR_REG_COUNT-1}).")
        return self.LRRegs[index]

    def Write_LR(self, index: int, value: Data):
        """Writes a Data object to the LR register file."""
        if not (0 <= index < LR_REG_COUNT):
            raise IndexError(f"LR Register Error: Index {index} is out of bounds (0-{LR_REG_COUNT-1}).")
        if not isinstance(value, Data) or value.data_type != LR_REG_TYPE:
            raise TypeError(f"LR Register Error: Must write a Data object of type '{LR_REG_TYPE}', got '{value.data_type if isinstance(value, Data) else type(value)}'.")
        self.LRRegs[index] = value

    # --- Configuration Register (CR) Methods ---

    def Read_CR(self, index: int) -> Data:
        """Reads a Data object from the CR register file."""
        if not (0 <= index < CR_REG_COUNT):
            raise IndexError(f"CR Register Error: Index {index} is out of bounds (0-{CR_REG_COUNT-1}).")
        return self.CRRegs[index]

    def Write_CR(self, index: int, value: Data):
        """Writes a Data object to the CR register file."""
        if not (0 <= index < CR_REG_COUNT):
            raise IndexError(f"CR Register Error: Index {index} is out of bounds (0-{CR_REG_COUNT-1}).")
        if not isinstance(value, Data) or value.data_type != CR_REG_TYPE:
            raise TypeError(f"CR Register Error: Must write a Data object of type '{CR_REG_TYPE}', got '{value.data_type if isinstance(value, Data) else type(value)}'.")
        self.CRRegs[index] = value

    def __repr__(self):
        return f"Registers(GP={GP_REG_COUNT}, LR={LR_REG_COUNT}, CR={CR_REG_COUNT})"

    # --- NEW DISPLAY METHOD ---
    
    def Display_State(self):
        """
        Prints the current non-zero values of the LR and CR register files
        for debugging.
        """
        print("\n--- Register State ---")
        
        # Display LR Registers
        print(f"LR Registers (Total: {LR_REG_COUNT}):")
        lr_found = False
        for i, reg in enumerate(self.LRRegs):
            if reg.data_decimal != 0:
                print(f"  LR{i}: {reg.data_decimal}")
                lr_found = True
        if not lr_found:
            print("  (all zero)")
            
        # Display CR Registers
        print(f"\nCR Registers (Total: {CR_REG_COUNT}):")
        cr_found = False
        for i, reg in enumerate(self.CRRegs):
            if reg.data_decimal != 0:
                print(f"  CR{i}: {reg.data_decimal}")
                cr_found = True
        if not cr_found:
            print("  (all zero)")
        print("------------------------")

