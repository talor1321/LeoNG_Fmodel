# This file defines the Instruction Set Architecture (ISA).
# It is the "single source of truth" for all valid operations
# and their expected argument types.

from enum import Enum, auto

# 1. OpCode Enum
class OpCode(Enum):
    """
    Defines the set of operations for the processor.
    """
    ADD = auto()
    LOAD = auto()
    # SET = auto() <-- Removed
    MAC = auto()
    MAC_OFFSET = auto()
    JUMP = auto()
    JE = auto()
    QNSTORE = auto()
    SET_CR = auto() # <-- Added
    SET_LR = auto() # <-- Added

# 2. ISA Definition
# This dictionary now maps each OpCode to a LIST OF DATA TYPES
# for its expected arguments.
#
# The types used in these lists must match the types defined
# in Data.py (e.g., 'int8', 'fp8', 'int32', 'int1024').
#
# This allows for future flexibility, e.g., an instruction
# could take ['int8', 'int1024', 'fp8'] as arguments.

ISA_DEFINITION = {
    # ADD LR, imm -> [int8 (LR num), int8 (imm)]
    OpCode.ADD: ['int8', 'int8', 'int8'],
    
    # LOAD RX, CR, LR -> [int8 (RX num), int8 (CR num), int8 (LR num)]
    OpCode.LOAD: ['int8', 'int8', 'int8'],
    
    # SET entry is removed.
    
    # MAC RZ, RX, RY, DTYPE -> [int8(RZ), int8(RX), int8(RY), int8(DTYPE)]
    OpCode.MAC: ['int8', 'int8', 'int8', 'int8'],
    
    # MAC_OFFSET RZ, RX, RY, LR, DTYPE -> [int8(RZ), int8(RX), int8(RY), int8(LR), int8(DTYPE)]
    OpCode.MAC_OFFSET: ['int8', 'int8', 'int8', 'int8', 'int8'],
    
    # JUMP Label -> [int8 (Label_ID or Address)]
    OpCode.JUMP: ['int8'], 
    
    # JE LR, imm, Label -> [int8(LR), int8(imm), int8(Label)]
    OpCode.JE: ['int8', 'int8', 'int8'],
    
    # QNSTORE RX, CR, LR, QNTYPE -> [int8(RX), int8(CR), int8(LR), int8(QNTYPE)]
    OpCode.QNSTORE: ['int8', 'int8', 'int8', 'int8'],

    # --- NEW SET INSTRUCTIONS ---
    # SET_CR CR, imm -> [int8 (CR num), int32 (imm)]
    OpCode.SET_CR: ['int8', 'int32'],
    
    # SET_LR LR, imm -> [int8 (LR num), int32 (imm)]
    OpCode.SET_LR: ['int8', 'int32'],
}

