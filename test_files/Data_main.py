# The file is now Data.py, so we import from 'Data' (case-sensitive)
import sys
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)
from Data import Data

def simple_data_test():
    d1 = Data(data_type='int1024', data_decimal=3)
    print(f"Result: {d1}")
    
    # We can also access the fields directly:
    print(f"  Calculated String (last 16 bits): ...{d1.data_string[-16:]}")
    print(f"  Decimal Value: {d1.data_decimal}")
    

if __name__ == "__main__":
    simple_data_test()
