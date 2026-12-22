# operation-blackout
# 🔐 Operation Blackout – Hidden Message Decoding

## 1. Project Overview
Operation Blackout is a Python-based decoding task where a hidden message is embedded inside a numerical NumPy array.

The objective is to analyse the encoded data, visualise it and apply image transformations to reveal the hidden message.

## 2. Technologies Used
- Python
- NumPy
- Matplotlib
- Visual Studio Code

## 3. Dataset Information
- File: `operation_blackout_encoded_array.npy`
- Total elements: 4096
- Data type: Unsigned 8-bit integer (uint8)
- Matrix dimensions: 64 × 64

## 4. Methodology

1. Loaded the encoded NumPy array.
2. Examined its dimensions and data type.
3. Reshaped the array into a 64 × 64 matrix.
4. Displayed the matrix as a grayscale image.
5. Applied different transformations:
   - Transpose
   - Horizontal flip
   - Vertical flip
   - Rotation
6. Identified the correct transformation to reveal the message.

## 5. Final Result

The hidden message successfully decoded was:

**HI LOL**

## 6. Project Files

| File | Description |
|---|---|
| `operation_blackout.py` | Python decoding program |
| `operation_blackout_encoded_array.npy` | Original encoded dataset |
| `README.md` | Project documentation |
| `screenshots/` | Decoded message screenshot |

## 7. Conclusion

The project demonstrates how Python, NumPy and Matplotlib can be used to analyse numerical data, visualise hidden patterns and decode information through image transformations.
