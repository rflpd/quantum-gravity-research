"""ctypes adapter preserving the tested extended split-product operation order."""
import ctypes
from pathlib import Path
import numpy as np
from sgb_split_product import split

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT/'data/derived/sgb-native-split-v1/libsplit.so'
_library = None


def library():
    global _library
    if _library is None:
        _library = ctypes.CDLL(str(LIBRARY))
        assert ctypes.sizeof(ctypes.c_longdouble)==np.dtype(np.longdouble).itemsize
        assert _library.split_mantissa()==np.finfo(np.longdouble).nmant+1
        assert _library.split_mantissa()>=54
        pointer = ctypes.POINTER(ctypes.c_longdouble)
        _library.split_product.argtypes = [ctypes.c_size_t]*3+[pointer]*5
        _library.split_product.restype = ctypes.c_int
    return _library


def rows_product(left,parts):
    ah,al = [np.ascontiguousarray(v) for v in split(left)]
    bh,bl = [np.ascontiguousarray(v,dtype=np.longdouble) for v in parts]
    assert ah.ndim==2 and bh.ndim==2 and ah.shape[1]==bh.shape[0]
    assert ah.shape==al.shape and bh.shape==bl.shape
    output = np.empty((len(left),bh.shape[1]),dtype=np.longdouble)
    pointer = ctypes.POINTER(ctypes.c_longdouble)
    args = [v.ctypes.data_as(pointer) for v in (ah,al,bh,bl,output)]
    if library().split_product(len(left),ah.shape[1],bh.shape[1],*args)!=0:
        raise MemoryError('Native split-product allocation failed')
    return output
