# This file centralizes all architectural configurations

# --- Register File Counts ---
GP_REG_COUNT = 12
LR_REG_COUNT = 16
CR_REG_COUNT = 16

# --- Register File Data Types ---
# These MUST match the type keys defined in Data.py
GP_REG_TYPE = 'int1024'
LR_REG_TYPE = 'int32'
CR_REG_TYPE = 'int32'

# --- Memory Configuration ---
# (We can move Xmem's constants here too)
XMEM_ROWS = 1024
XMEM_ROW_TYPE = 'int1024'
