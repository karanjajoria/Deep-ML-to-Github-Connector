"""Run the Digit Network Forward (easy)
https://www.deep-ml.com/problems/1994?from=Neural%20Nets%20to%20GPT
status: unsolved
"""

import numpy as np
import maths

def digit_network_forward(image, weights, biases):
    """Run an image through a fully connected sigmoid network.

    Returns (output activations rounded to 4 decimals, predicted digit).
    """

    # Step 1: Flatten image
    def flatten(image: list[list]):
        image = np.concatenate(image).tolist()
        return image
    
    # Actiation Function
    def sigmoid_fx (element: float) -> float|int:
        z = 1 / (1 + maths.exp(- element))
        return z

    
    pass
