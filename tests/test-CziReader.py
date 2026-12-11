
import czifile

from src.utils import *
from src.CziReader import *


czi = CziReader("./tests/czi/DAT02_22C_R01-1.czi")


czi.scenes.sizes.get("X")
