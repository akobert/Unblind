import ROOT
from ROOT import *
import os
from array import array
import math
from math import *
import sys
import glob
import csv
import ctypes
from ctypes import *
import XRootD
from pyxrootd import client
import numpy as np

from drawRData_Sig_Accept import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")

	Mass = np.array([10, 20, 25, 50, 75, 100, 125, 150], dtype="int")
	All = np.array([4971.0, 5523.0, 5759.0, 6519.0, 6299.0, 5220.0, 4541.0, 4736.0], dtype="float") #Events After Selection
	Pass = np.array([482.0, 1146.0, 1310.0, 1604.0, 1678.0, 1080.0, 696.0, 530.0], dtype="float") #Passing PN Score Events
	Fail = np.array([4489.0, 4377.0, 4449.0, 4815.0, 4621.0, 4140.0, 3845.0, 4206.0], dtype="float") #Failing PN Score Events
	Total = np.array([512198.0, 496832.0, 506084.0, 506043.0, 498106.0, 500455.0, 492694.0, 503417.0], dtype="float") #Total Events Generated

	Filter = np.array([0.9493, 0.9469, 0.9369, 0.9423, 0.9487, 0.9498, 0.954, 0.9646]) #Filter Efficiency of Signal MC Generation

	print(Total)

	for i in range(0, Total.size):
		Total[i] = Total[i]/Filter[i]
	
	print(Total)

	name = "Sig_Accept"
	tag = "(2016)"
	RData = drawRData(name, Mass, All, Pass, Fail, Total, tag)
	print("Signal Acceptance Drawing Finished")
