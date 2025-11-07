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

from drawRData_PNplots import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2018/NanoTool_UL_ParticleNet/M75_UL_nano_merged.root"
	name = "75 GeV Signal"
	savename = "M75"
	RData = drawRData(name, savename, ifile1)
	print("PN Plots Drawing Finished")
