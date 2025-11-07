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
	All = np.array([3309.0, 3726.0, 3968.0, 4692.0, 4742.0, 3785.0, 3286.0, 3190.0], dtype="float") #Events After Selection
	Pass = np.array([315.0, 760.0, 922.0, 1165.0, 1250.0, 891.0, 516.0, 361.0], dtype="float") #Passing N2DDT Events
	Fail = np.array([2994.0, 2966.0, 3046.0, 3527.0, 3493.0, 2894.0, 2770.0, 2829.0], dtype="float") #Failing N2DDT Events
	Total = np.array([499072.0, 487317.0, 495785.0, 496133.0, 496846.0, 490390.0, 496239.0, 496687.0], dtype="float") #Total Events Generated

	Filter = np.array([0.9493, 0.9469, 0.9369, 0.9423, 0.9487, 0.9498, 0.954, 0.9646]) #Filter Efficiency of Signal MC Generation

	print(Total)

	for i in range(0, Total.size):
		Total[i] = Total[i]/Filter[i]
	
	print(Total)

	name = "Sig_Accept"
	tag = "(2017)"
	RData = drawRData(name, Mass, All, Pass, Fail, Total, tag)
	print("Signal Acceptance Drawing Finished")
