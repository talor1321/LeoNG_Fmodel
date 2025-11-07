# This script tests the execution of instructions.
# It will test SET_CR and SET_LR and then display the register state.
import sys
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from Data import Data
from ISA import OpCode
from Instruction import Instruction
from Registers import Registers
# We don't use memory, but Exec() needs it. We can pass None.
# from Xmem import Xmem 


def test_set_instructions():
    print("--- Testing SET_CR and SET_LR Instructions ---")

    # 1. Initialize the processor's components
    registers = Registers()
    memory = None # Not needed for SET, but Exec() requires it
    
    # 2. Create and execute SET_CR instruction
    # We want to run: SET_CR CR5, 12345
    # print("\nCreating instruction: SET_CR CR5, 12345") <-- No longer hard-coded
    try:
        # Create the arguments (Data objects)
        cr_index_arg = Data(data_type='int8', data_decimal=5)
        cr_value_arg = Data(data_type='int32', data_decimal=12345)
        
        # Create the instruction
        instr_set_cr = Instruction(OpCode.SET_CR, [cr_index_arg, cr_value_arg])
        
        # --- UPDATED PRINT ---
        # Now we print the instruction object itself
        print(f"\nCreated instruction: {instr_set_cr.Display()}")
        
        # Execute the instruction
        instr_set_cr.Exec(registers, memory)

    except (ValueError, TypeError) as e:
        print(f"Error creating/executing SET_CR: {e}")


    # 3. Create and execute SET_LR instruction
    # We want to run: SET_LR LR8, 9876
    # print("\nCreating instruction: SET_LR LR8, 9876") <-- No longer hard-coded
    try:
        # Create the arguments (Data objects)
        lr_index_arg = Data(data_type='int8', data_decimal=8)
        lr_value_arg = Data(data_type='int32', data_decimal=9876)
        
        # Create the instruction
        instr_set_lr = Instruction(OpCode.SET_LR, [lr_index_arg, lr_value_arg])
        
        # --- UPDATED PRINT ---
        # Print the instruction object
        print(f"\nCreated instruction: {instr_set_lr.Display()}")
        
        # Execute the instruction
        instr_set_lr.Exec(registers, memory)

    except (ValueError, TypeError) as e:
        print(f"Error creating/executing SET_LR: {e}")

    # --- 4. NEW: Test another SET_CR instruction ---
    # We want to run: SET_CR CR10, 555
    try:
        # Create the arguments (Data objects)
        cr_index_arg = Data(data_type='int8', data_decimal=10)
        cr_value_arg = Data(data_type='int32', data_decimal=555)
        
        # Create the instruction
        instr_set_cr_2 = Instruction(OpCode.SET_CR, [cr_index_arg, cr_value_arg])
        
        # Print and execute
        print(f"\nCreated instruction: {instr_set_cr_2.Display()}")
        instr_set_cr_2.Exec(registers, memory)

    except (ValueError, TypeError) as e:
        print(f"Error creating/executing SET_CR: {e}")


    # --- 5. NEW: Test another SET_LR instruction ---
    # We want to run: SET_LR LR3, 7
    try:
        # Create the arguments (Data objects)
        lr_index_arg = Data(data_type='int8', data_decimal=3)
        lr_value_arg = Data(data_type='int32', data_decimal=7)
        
        # Create the instruction
        instr_set_lr_2 = Instruction(OpCode.SET_LR, [lr_index_arg, lr_value_arg])
        
        # Print and execute
        print(f"\nCreated instruction: {instr_set_lr_2.Display()}")
        instr_set_lr_2.Exec(registers, memory)

    except (ValueError, TypeError) as e:
        print(f"Error creating/executing SET_LR: {e}")


    # 6. Display the final register state to verify
    # We expect to see:
    #   CR5 = 12345, CR10 = 555
    #   LR3 = 7, LR8 = 9876
    registers.Display_State()


if __name__ == "__main__":
    test_set_instructions()

