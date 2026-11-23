"""Explicit pairwise and Neumaier accumulation of extended products."""
import numpy as np


def pairwise(row,matrix):
    terms = np.ascontiguousarray(matrix.T,dtype=np.longdouble)*np.asarray(row,dtype=np.longdouble)[None,:]
    while terms.shape[1]>1:
        count = terms.shape[1]//2
        merged = terms[:,:2*count:2]+terms[:,1:2*count:2]
        if terms.shape[1]%2:
            merged = np.column_stack((merged,terms[:,-1]))
        terms = merged
    return terms[:,0]


def compensated(row,matrix):
    matrix = np.asarray(matrix,dtype=np.longdouble)
    total = np.zeros(matrix.shape[1],dtype=np.longdouble)
    correction = np.zeros_like(total)
    for value,coefficients in zip(np.asarray(row,dtype=np.longdouble),matrix):
        term = value*coefficients
        updated = total+term
        correction += np.where(abs(total)>=abs(term),(total-updated)+term,(term-updated)+total)
        total = updated
    return total+correction
