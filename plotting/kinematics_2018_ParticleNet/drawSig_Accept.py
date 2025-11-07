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
	All = np.array([26837.0, 26545.0, 27835.0, 26021.0, 21269.0, 19559.0, 20607.0, 21867.0], dtype="float") #Events After Selection
	Pass = np.array([1375.0, 3343.0, 3688.0, 3945.0, 2435.0, 1315.0, 859.0, 674.0], dtype="float") #Passing N2DDT Events
	Fail = np.array([25462.0, 23202.0, 24147.0, 22076.0, 18834.0, 18244.0, 19748.0, 21193.0], dtype="float") #Failing N2DDT Events
	Total = np.array([501525.0, 493822.0, 496157.0, 492039.0, 496487.0, 473228.0, 492822.0, 473228.0], dtype="float") #Total Events Generated
	Trigger = np.array([117717.0, 115341.0, 120087.0, 121988.0, 125627.0, 123113.0, 132063.0, 137167.0], dtype="float") #Events Passing Trigger
	Pho = np.array([93468.0, 91730.0, 95655.0, 97277.0, 99236.0, 98210.0, 106866.0, 112868.0], dtype="float") #Events passing min photon pT

	Filter = np.array([0.9493, 0.9469, 0.9369, 0.9423, 0.9487, 0.9498, 0.954, 0.9646]) #Filter Efficiency of Signal MC Generation

	print(Total)

	for i in range(0, Total.size):
		Total[i] = Total[i]/Filter[i]
	
	print(Total)

	name = "Sig_Accept"
	tag = "(2018)"
	RData = drawRData(name, Mass, All, Pass, Fail, Total, tag)

	name = "Sig_Accept_Trig"
	tag = "(2018)"
	RData = drawRData(name, Mass, All, Pass, Fail, Trigger, tag)

	name = "Sig_Accept_Pho"
	tag = "(2018)"
	RData = drawRData(name, Mass, All, Pass, Fail, Pho, tag)







	print("Signal Acceptance Drawing Finished")
