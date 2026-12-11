
import czifile

from src.utils import *
from src.RO_index import *


czi = czifile.CziFile("./tests/czi/DAT02_22C_R01-1.czi", squeeze=False)

# scene = czi.scenes()
# arr = scene.asarray()
# e405 = np.take(arr, indices=0, axis=0)
# e488 = np.take(arr, indices=1, axis=0)

# ro = RO_index(e405, e488)

# lut = gray_to_lut(ro)

# Image.fromarray(lut).show()

czi.scenes().dims
