# This file defines the Instruction class.
# It validates the *type* of each argument against ISA_DEFINITION.
# It now requires the processor's Registers and Memory to execute.

from typing import List, TYPE_CHECKING
from Data import Data
# We import the ISA definitions from our new file
from ISA import OpCode, ISA_DEFINITION
# Import all register types for validation
# --- FIX: Added GP_REG_TYPE to this import line ---
from Configs import LR_REG_TYPE, CR_REG_TYPE, GP_REG_TYPE, XMEM_ROW_TYPE 

# Use TYPE_CHECKING to avoid circular imports at runtime
# These are only needed for type hints
if TYPE_CHECKING:
    from Registers import Registers
    from Xmem import Xmem


class Instruction:
    """
    Represents a single processor instruction.
    
    This class validates the arguments upon initialization and
    contains the execution logic for each operation.
    """
    
    def __init__(self, operation: OpCode, arguments: List[Data]):
        """
        Initializes the instruction.
        """
        self.operation = operation
        self.arguments = arguments
        
        # --- VALIDATION LOGIC ---
        # 1. Check if this operation is defined in the ISA.
        if operation not in ISA_DEFINITION:
            raise ValueError(f"Operation {operation.name} is not defined in ISA_DEFINITION.")
            
        # 2. Get the list of expected argument *types*.
        expected_types = ISA_DEFINITION[operation]
        
        # 3. Check if the *number* of arguments matches.
        if len(self.arguments) != len(expected_types):
            raise ValueError(
                f"Instruction {operation.name} expects {len(expected_types)} arguments, "
                f"but got {len(self.arguments)}."
            )
            
        # 4. Check if the *type* of each argument matches.
        for i, arg in enumerate(self.arguments):
            expected_type = expected_types[i]
            if arg.data_type != expected_type:
                raise TypeError(
                    f"Instruction {operation.name} argument {i} "
                    f"expects type '{expected_type}', but got '{arg.data_type}'."
                )
        
        # If we get here, the instruction is valid.
        
    def __repr__(self):
        # A simple representation for debugging
        arg_types = [arg.data_type for arg in self.arguments]
        return f"Instruction(Op={self.operation.name}, Args={arg_types}) (Valid)"

    # --- NEW DISPLAY METHOD ---
    
    def Display(self) -> str:
        """
        Returns a human-readable, assembly-like string of the instruction.
        e.g., "SET_CR 5, 12345"
        """
        # Get the opcode name, e.g., "SET_CR"
        op_name = self.operation.name
        
        # Get the decimal value of each argument
        arg_values = [str(arg.data_decimal) for arg in self.arguments]
        
        # Join them together
        return f"{op_name} {', '.join(arg_values)}"

    # --- Main Execution Dispatcher ---
    
    def Exec(self, registers: 'Registers', memory: 'Xmem'):
        """
        Executes the instruction by dispatching to the correct method.
        Requires the Registers and Memory objects to interact with.
        """
        # Use the new Display method for logging
        print(f"--- Executing: {self.Display()} ---")
        
        # This acts as a dispatcher based on the operation
        if self.operation == OpCode.ADD:
            self.ADD(registers, memory)
        # elif self.operation == OpCode.ADD_LR: # <-- Removed
        #     self.ADD_LR(registers, memory)
        elif self.operation == OpCode.LOAD:
            self.LOAD(registers, memory)
        elif self.operation == OpCode.MAC:
            self.MAC(registers, memory)
        elif self.operation == OpCode.MAC_OFFSET:
            self.MAC_OFFSET(registers, memory)
        elif self.operation == OpCode.JUMP:
            self.JUMP(registers, memory)
        elif self.operation == OpCode.JE:
            self.JE(registers, memory)
        elif self.operation == OpCode.QNSTORE:
            self.QNSTORE(registers, memory)
        elif self.operation == OpCode.SET_CR: 
            self.SET_CR(registers, memory)
        elif self.operation == OpCode.SET_LR: 
            self.SET_LR(registers, memory)
        else:
            raise NotImplementedError(f"Execution logic for {self.operation.name} is not implemented.")

    # --- Implemented & Placeholder Methods ---

    def ADD(self, registers: 'Registers', memory: 'Xmem'):
        # ADD is defined in ISA as ['int8', 'int8', 'int8']
        # Assumes: ADD Rd(arg0), Rs1(arg1), Rs2(arg2)
        
        # 1. Get register indices from arguments
        dest_idx = self.arguments[0].data_decimal
        src1_idx = self.arguments[1].data_decimal
        src2_idx = self.arguments[2].data_decimal

        # 2. Read the Data objects from the source GP registers
        src1_data = registers.Read_GP(src1_idx)
        src2_data = registers.Read_GP(src2_idx)
        
        # 3. Get their decimal values
        val1 = src1_data.data_decimal
        val2 = src2_data.data_decimal
        
        # 4. Calculate the result
        result_val = val1 + val2
        
        # 5. Create a new 1024-bit Data object. The Data class constructor
        #    will automatically handle 1024-bit overflow (truncation).
        result_data = Data(data_type=GP_REG_TYPE, data_decimal=result_val)

        # 6. Write the result back to the destination GP register
        print(f"  (Implemented) ADD: Writing GP{dest_idx} = {val1} + {val2} (Result: {result_val})")
        registers.Write_GP(dest_idx, result_data)
        pass

    def LOAD(self, registers: 'Registers', memory: 'Xmem'):
        # LOAD is defined in ISA as ['int8', 'int8', 'int8']
        # Assumes: LOAD RX(arg0), CR(arg1), LR(arg2)
        
        # 1. Get register indices from arguments
        rx_index = self.arguments[0].data_decimal
        cr_index = self.arguments[1].data_decimal
        lr_index = self.arguments[2].data_decimal

        # 2. Read decimal values from CR and LR registers
        cr_val = registers.Read_CR(cr_index).data_decimal
        lr_val = registers.Read_LR(lr_index).data_decimal
        
        # 3. Calculate the memory address
        address = cr_val + lr_val
        
        # 4. Read the data from memory
        print(f"  (Implemented) LOAD: Reading from Mem[{address}] (CR{cr_index}[{cr_val}] + LR{lr_index}[{lr_val}])...")
        data_from_mem = memory.Read(address)
        
        # 5. Check types. Memory data must match GP register type.
        #    (XMEM_ROW_TYPE and GP_REG_TYPE are both 'int1024' via Configs.py)
        if data_from_mem.data_type != GP_REG_TYPE: # <-- This line will now work
            raise TypeError(
                f"LOAD Error: Memory data type ({data_from_mem.data_type}) "
                f"does not match GP register type ({GP_REG_TYPE})."
            )
            
        # 6. Write the data to the GP register
        print(f"  (Implemented) LOAD: Writing GP{rx_index} = {data_from_mem.data_decimal}")
        registers.Write_GP(rx_index, data_from_mem)
        pass

    # def ADD_LR(...): <-- Removed

    def MAC(self, registers: 'Registers', memory: 'Xmem'):
        print(f"  (Placeholder) Executing MAC logic...")
        pass

    def MAC_OFFSET(self, registers: 'Registers', memory: 'Xmem'):
        print(f"  (Placeholder) Executing MAC_OFFSET logic...")
        pass

    def JUMP(self, registers: 'Registers', memory: 'Xmem'):
        print(f"  (Placeholder) Executing JUMP logic...")
        pass

    def JE(self, registers: 'Registers', memory: 'Xmem'):
        print(f"  (Placeholder) Executing JE logic...")
        pass

    def QNSTORE(self, registers: 'Registers', memory: 'Xmem'):
        print(f"  (Placeholder) Executing QNSTORE logic...")
        pass
        
    def SET_CR(self, registers: 'Registers', memory: 'Xmem'):
        # SET_CR is defined in ISA as ['int8', 'int32']
        # Assumes: SET_CR CR(arg0), immediate_val(arg1)
        
        # Arg 0: CR Register Index (from an 'int8' Data object)
        cr_index = self.arguments[0].data_decimal
        
        # Arg 1: Immediate Value (this is an 'int32' Data object)
        data_to_write = self.arguments[1]
        
        # We must check that this data_to_write is the correct type for a CR reg
        if data_to_write.data_type != CR_REG_TYPE:
            raise TypeError(f"SET_CR Error: Mismatch between immediate type ({data_to_write.data_type}) and register type ({CR_REG_TYPE})")

        print(f"  (Implemented) SET_CR: Writing CR{cr_index} = {data_to_write.data_decimal}")
        registers.Write_CR(cr_index, data_to_write)
        pass

    def SET_LR(self, registers: 'Registers', memory: 'Xmem'):
        # SET_LR is defined in ISA as ['int8', 'int32']
        # Assumes: SET_LR LR(arg0), immediate_val(arg1)
        
        # Arg 0: LR Register Index (from an 'int8' Data object)
        lr_index = self.arguments[0].data_decimal
        
        # Arg 1: Immediate Value (this is an 'int32' Data object)
        data_to_write = self.arguments[1]
        
        # We must check that this data_to_write is the correct type for an LR reg
        if data_to_write.data_type != LR_REG_TYPE:
            raise TypeError(f"SET_LR Error: Mismatch between immediate type ({data_to_write.data_type}) and register type ({LR_REG_TYPE})")

        print(f"  (Implemented) SET_LR: Writing LR{lr_index} = {data_to_write.data_decimal}")
        registers.Write_LR(lr_index, data_to_write)
        pass

