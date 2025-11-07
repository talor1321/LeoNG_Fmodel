# This script runs a full end-to-end test of the processor model.
# 1. Writes to memory
# 2. Sets up registers
# 3. Loads from memory
# 4. Performs an ADD
# 5. Displays the final state

# --- IMPORT FIX ---
# This block adds the parent directory (your project root) to the system path
# so that Python can find all the processor modules.
import sys
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)
# --- END IMPORT FIX ---

from Data import Data
from ISA import OpCode
from Instruction import Instruction
from Registers import Registers
from Xmem import Xmem
from Configs import XMEM_ROW_TYPE # Get memory type from configs


def run_full_test():
    """
    Runs a full test: WRITE -> SETs -> LOAD -> ADD -> DISPLAY
    """
    print("--- Running Full Integration Test ---")

    # 1. Initialize all processor components
    registers = Registers()
    memory = Xmem()

    # 2. Write a value to memory
    # We will write the value 42 to memory address 100.
    test_address = 100
    test_value = 42
    
    try:
        data_to_write = Data(data_type=XMEM_ROW_TYPE, data_decimal=test_value)
        memory.Write(test_address, data_to_write)
        print(f"Setup: Wrote {test_value} to Mem[{test_address}]")
    except (ValueError, TypeError, IndexError) as e:
        print(f"Error during memory write setup: {e}")
        return

    # 3. Set CR and LR registers to calculate the address
    # We want the address to be 100. Let's use CR5=100 and LR2=0.
    # Instruction: SET_CR 5, 100
    instr_set_cr = Instruction(OpCode.SET_CR, [Data('int8', 5), Data('int32', 100)])
    
    # Instruction: SET_LR 2, 0
    instr_set_lr = Instruction(OpCode.SET_LR, [Data('int8', 2), Data('int32', 0)])

    # Execute the SETs
    instr_set_cr.Exec(registers, memory)
    instr_set_lr.Exec(registers, memory)

    # 4. Load the value from XMEM into GP1
    # Instruction: LOAD 1, 5, 2  (GP1 <- Mem[CR5 + LR2] which is Mem[100])
    instr_load = Instruction(OpCode.LOAD, [Data('int8', 1), Data('int8', 5), Data('int8', 2)])
    instr_load.Exec(registers, memory)

    # 5. Add the register to itself (multiply by 2)
    # Instruction: ADD 1, 1, 1   (GP1 <- GP1 + GP1 which is 42 + 42)
    instr_add = Instruction(OpCode.ADD, [Data('int8', 1), Data('int8', 1), Data('int8', 1)])
    instr_add.Exec(registers, memory)

    # 6. Display the final register state
    # We expect to see:
    #   GP1 = 84
    #   CR5 = 100
    #   LR2 = 0
    print("\n--- Final State Verification ---")
    registers.Display_State()
    
    # Final check
    final_gp1_val = registers.Read_GP(1).data_decimal
    if final_gp1_val == 84:
        print(f"Test PASS: GP1 = {final_gp1_val}")
    else:
        print(f"Test FAIL: Expected 84, got {final_gp1_val}")


if __name__ == "__main__":
    run_full_test()
