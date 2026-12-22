# Operation Blackout 🔐
### Finding the Hidden Message Using Python

## About the Project

Operation Blackout was an interesting Python task where I was given an encoded NumPy array containing a hidden message. My job was to investigate the data, figure out how it was stored and find a way to reveal the original message.

At first, it wasn't obvious how a simple numerical array could contain readable text. So I started experimenting with the data and visualising it.

## How I Approached the Problem

### 1. Understanding the Dataset

The first thing I did was load the provided `.npy` file using NumPy.

I checked its basic properties and found that:
- It contained 4096 elements.
- The data type was `uint8`.
- The array was one-dimensional.

### 2. Reshaping the Array

Since the array contained 4096 values, I realised that it could be reshaped into a 64 × 64 matrix.

I used NumPy's reshape function to convert it into a two-dimensional array.

### 3. Visualising the Data

Next, I used Matplotlib to display the matrix as a grayscale image.

This was where things became interesting. Instead of random-looking numbers, I could see patterns that appeared to form a hidden message.

### 4. Experimenting with Transformations

The message wasn't immediately readable in its original orientation.

I experimented with different transformations to understand how the image was arranged. These included:

- Transposing the matrix.
- Flipping it horizontally.
- Flipping it vertically.
- Rotating it by different angles.
- Combining flipping and rotation operations.

I displayed multiple transformed versions and compared them to identify the correct orientation.

### 5. Decoding the Message

After trying different combinations, I discovered that the horizontal flip followed by the appropriate rotation revealed the message in its readable orientation.

The hidden message was:

# HI LOL

## Tools and Technologies

- Python – Main programming language.
- NumPy – Loading, reshaping and transforming the array.
- Matplotlib – Visualising the encoded data.
- VS Code – Writing and executing the Python program.
- GitHub – Maintaining and documenting the project.

## Project Files

| File | Description |
|---|---|
| `operation_blackout.py` | Python program used to decode the message. |
| `operation_blackout_encoded_array.npy` | Original encoded dataset. |
| `README.md` | Project documentation. |
| `screenshots/` | Screenshots of the decoding process and final result. |

## What I Learned

This task helped me understand that solving a programming problem is not always about knowing the answer immediately.

I learned how to:
- Work with NumPy arrays.
- Understand array dimensions and data types.
- Reshape numerical data.
- Visualise data using Matplotlib.
- Experiment with matrix transformations.
- Debug and test different approaches instead of randomly guessing.

## Final Thoughts

What initially looked like a collection of numbers turned out to be a hidden image containing a message.

The most interesting part was experimenting with different orientations until everything finally made sense. It was a good practical introduction to Python, data visualisation and problem-solving.

![Decoded Message](figure%201.png)

*Figure 1: Final decoded hidden message*
