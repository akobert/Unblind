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

from drawRData_GJpf import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2018/NanoTool_UL_ParticleNet/GJ_UL.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2018/NanoTool_UL_ParticleNet/M50_UL_nano_merged.root"
	name = "2018_GJratio"
	RData = drawRData(name, ifile1, ifile2)
	print("GJratio Drawing Finished")
