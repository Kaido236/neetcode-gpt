import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        ez = np.exp(z-np.max(z))
        return np.round(ez/np.sum(ez),4)
