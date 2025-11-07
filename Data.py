import math
from typing import Union 

# --- Data Type Mappings ---
# This dictionary is required by the Data class constructor.
TYPE_BIT_MAP = {
    'int8': 8,
    'fp8': 8,
    'int32': 32,
    'int1024': 1024
}

# --- FP8 (E3M4) Conversion Functions ---

def _float_to_e3m4_binary_string(val: float) -> str:
    
    
    # --- Handle Special Values ---
    s_bit = '1' if val < 0 else '0'
    
    if math.isnan(val):
        return '01111000' # Standard NaN (S=0, E=max, M=non-zero)
    if math.isinf(val):
        return s_bit + '1110000' # S, E=max, M=0
    if val == 0:
        return s_bit + '0000000' # S, E=0, M=0 (Positive/Negative Zero)

    abs_val = abs(val)
    bias = 3
    
    # --- Clamp to Max Value (15.5) ---
    # Max normal: (1 + 15/16) * 2^(6-3) = 15.5
    max_val = 15.5
    if abs_val > max_val:
        return s_bit + '1110000' # Infinity

    # --- Min Normal Value (0.25) ---
    # Min normal: (1 + 0/16) * 2^(1-3) = 0.25
    min_normal = 0.25
    
    if abs_val >= min_normal:
        # --- Normalized Path ---
        # Find exponent
        exp = math.floor(math.log2(abs_val))
        biased_exp = exp + bias
        
        # Calculate mantissa: (abs_val / (2**exp)) - 1
        # (2**4) * ((abs_val / (2**exp)) - 1)
        mantissa_bits = round(16 * (abs_val / (2**exp) - 1))
        
        if mantissa_bits == 16:
            # Handle rounding overflow (e.g., 1.999... rounds to 2.0)
            mantissa_bits = 0
            biased_exp += 1

        if biased_exp > 6:
            # Overflowed to Infinity
            return s_bit + '1110000'
            
        exp_str = format(biased_exp, '03b')
        mant_str = format(mantissa_bits, '04b')
        return s_bit + exp_str + mant_str

    else:
        # --- Subnormal Path ---
        # Min subnormal: (0 + 1/16) * 2^(1-3) = 1/64 = 0.015625
        min_subnormal = 0.015625
        
        if abs_val < min_subnormal:
            return s_bit + '0000000' # Underflow to Zero

        # Calculate mantissa: val / 2^(1-bias)
        # mantissa_bits = round(val / (2**-2) * 16)
        mantissa_bits = round(abs_val * 64)
        
        exp_str = '000'
        mant_str = format(mantissa_bits, '04b')
        return s_bit + exp_str + mant_str

def _e3m4_binary_string_to_float(s: str) -> float:
    """
    Converts an 8-bit E3M4 (1-3-4) binary string back to a Python float.
    - 1 Sign bit
    - 3 Exponent bits (bias = 3)
    - 4 Mantissa bits
    """
    if len(s) != 8:
        raise ValueError("E3M4 string must be 8 bits.")

    sign_bit = s[0]
    exp_str = s[1:4]
    mant_str = s[4:8]
    
    sign = -1.0 if sign_bit == '1' else 1.0
    exp = int(exp_str, 2)
    mant = int(mant_str, 2)
    bias = 3
    
    # --- Handle Special Values ---
    if exp == 7: # E = max (111)
        if mant != 0:
            return math.nan
        else:
            return float('-inf') if sign_bit == '1' else float('inf')
            
    if exp == 0: # E = 0 (000)
        if mant == 0:
            return 0.0 * sign # Handle -0.0
        else:
            # Subnormal path
            val = (mant / 16.0) * (2**(1 - bias))
            return val * sign
            
    # --- Normalized Path ---
    val = (1.0 + mant / 16.0) * (2**(exp - bias))
    return val * sign


class Data:
    """
    Represents a data element with a specific type, storing both its decimal
    value and its explicit binary string representation.
    
    Initializing with one will calculate the other.
    
    Fields:
    1. data_type: The declared data type (e.g., 'int8', 'int1024').
    2. data_decimal: The decimal value this data represents.
    3. data_string: The actual data stored as a string of binary characters.
    """
    def __init__(self, data_type: str, data_decimal: Union[int, float] = None, data_string: str = None): # <-- This line was changed
        self.data_type = data_type.lower()
        
        if self.data_type not in TYPE_BIT_MAP:
            raise ValueError(f"Unsupported data type: {self.data_type}")
            
        self.bit_length = TYPE_BIT_MAP[self.data_type]
        
        # --- Bi-directional Update Logic ---
        
        if data_decimal is not None and data_string is not None:
            raise ValueError("Provide either data_decimal or data_string, not both.")
            
        if data_string is not None:
            # Initialize from string
            self._validate_string(data_string)
            self.data_string = data_string
            self._update_decimal_from_string()
            
        else:
            # Initialize from decimal (or default to 0)
            self.data_decimal = data_decimal if data_decimal is not None else 0
            self._update_string_from_decimal()

    def _validate_string(self, data_string: str):
        """Helper to validate a provided binary string."""
        if len(data_string) != self.bit_length:
            raise ValueError(
                f"Data string length ({len(data_string)} bits) does not match "
                f"required length for {self.data_type} ({self.bit_length} bits)."
            )
        if not all(c in '01' for c in data_string):
            raise ValueError("Data string must contain only '0's and '1's.")

    def _update_string_from_decimal(self):
        """
        Internal method to set self.data_string based on self.data_decimal.
        """
        val = 0
        
        if self.data_type == 'int8':
            # 8-bit two's complement
            val = int(round(self.data_decimal))
            val = max(-128, min(val, 127)) # Clamp
            if val < 0:
                val = (1 << self.bit_length) + val
            self.data_string = format(val, f'0{self.bit_length}b')

        elif self.data_type == 'int32': # <-- ADDED BLOCK
            # 32-bit two's complement
            val = int(round(self.data_decimal))
            # Clamp to 32-bit signed range
            val = max(-2147483648, min(val, 2147483647)) 
            if val < 0:
                val = (1 << self.bit_length) + val
            self.data_string = format(val, f'0{self.bit_length}b')

        elif self.data_type == 'int1024':
            # 1024-bit two's complement
            val = int(round(self.data_decimal))
            if val < 0:
                val = (1 << self.bit_length) + val
            
            binary_str = format(val, 'b')
            if len(binary_str) > self.bit_length:
                binary_str = binary_str[-self.bit_length:] # Truncate
            
            self.data_string = binary_str.zfill(self.bit_length) # Pad

        elif self.data_type == 'fp8':
            # Real E3M4 (1-3-4) fp8 conversion
            self.data_string = _float_to_e3m4_binary_string(self.data_decimal)

    def _update_decimal_from_string(self):
        """
        Internal method to set self.data_decimal based on self.data_string.
        """
        s = self.data_string
        
        if self.data_type == 'int8':
            # 8-bit two's complement to decimal
            val = int(s, 2)
            if s[0] == '1': # Check sign bit
                val -= (1 << self.bit_length) # Convert from 2's complement
            self.data_decimal = val

        elif self.data_type == 'int32': # <-- ADDED BLOCK
            # 32-bit two's complement to decimal
            val = int(s, 2)
            if s[0] == '1': # Check sign bit
                val -= (1 << self.bit_length) # Convert from 2's complement
            self.data_decimal = val

        elif self.data_type == 'int1024':
            # 1024-bit two's complement to decimal
            val = int(s, 2)
            if s[0] == '1': # Check sign bit
                val -= (1 << self.bit_length) # Convert from 2's complement
            self.data_decimal = val

        elif self.data_type == 'fp8':
            # E3M4 binary string to float
            self.data_decimal = _e3m4_binary_string_to_float(s)

    def __repr__(self):
        # Display the type, decimal value, length, and a truncated view of the data string
        if self.bit_length > 24:
            truncated_data = self.data_string[:8] + '...' + self.data_string[-8:]
        else:
            truncated_data = self.data_string
        return f"Data(Type='{self.data_type}', Dec={self.data_decimal}, Bits={self.bit_length}, Str='{truncated_data}')"

    def display_gpr(self) -> str:
        """Custom display for the 1024-bit GPR, showing start/end hex content."""
        if self.bit_length != 1024:
            return str(self)
        
        # Check if all bits are zero
        if '1' not in self.data_string:
             return "0x0... (1024-bit Zero)"

        # Convert binary string to byte array for hex display
        try:
            bytes_data = bytearray(int(self.data_string[i:i+8], 2) for i in range(0, 1024, 8))
        except ValueError:
             # Handle case where self.data_string is not perfectly divisible by 8 (shouldn't happen for 1024)
             return "0x0... (Error in binary conversion)"
             
        hex_bytes = ''.join([f'{b:02x}' for b in bytes_data])
        
        # Show 16 chars (8 bytes) from the start and 16 chars from the end, with ellipsis
        return f"0x{hex_bytes[:16]}...{hex_bytes[-16:]} (1024-bit)"

