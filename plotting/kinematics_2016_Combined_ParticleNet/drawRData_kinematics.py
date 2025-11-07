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

from drawRData import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/M10_UL_nano_2016_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/M25_UL_nano_2016_merged.root"
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/M50_UL_nano_2016_merged.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/M75_UL_nano_2016_merged.root"
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/WGamma_UL_nano_2016_merged.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/ZGamma_UL_nano_2016_merged.root"
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/GJ_UL_2016.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/TTBar_UL_nano_2016_merged.root"
	ifile9 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/Data_UL_2016.root"
	ifile10 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/QCD_UL_2016.root"

	ifile_sig20 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/M20_UL_nano_2016_merged.root"
	ifile_sig100 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/M100_UL_nano_2016_merged.root"
	ifile_sig125 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/M125_UL_nano_2016_merged.root"
	ifile_sig150 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016/NanoTool_UL_ParticleNet/M150_UL_nano_2016_merged.root"


	ifile11 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/M10_UL_nano_2016_merged.root"
	ifile12 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/M25_UL_nano_2016_merged.root"
	ifile13 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/M50_UL_nano_2016_merged.root"
	ifile14 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/M75_UL_nano_2016_merged.root"
	ifile15 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/WGamma_UL_nano_2016_merged.root"
	ifile16 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/ZGamma_UL_nano_2016_merged.root"
	ifile17 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/GJ_UL_2016.root"
	ifile18 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/TTBar_UL_nano_2016_merged.root"
	ifile19 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/Data_UL_2016.root"
	ifile20 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/QCD_UL_2016.root"
	
	ifile_sig20APV = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/M20_UL_nano_2016_merged.root"
	ifile_sig100APV = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/M100_UL_nano_2016_merged.root"
	ifile_sig125APV = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/M125_UL_nano_2016_merged.root"
	ifile_sig150APV = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2016APV/NanoTool_UL_ParticleNet/M150_UL_nano_2016_merged.root"


	name = "2016_Combined"
	ofile = "2016_Combined_plots.root"
	RData = drawRData(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, ifile9, ifile10, ifile11, ifile12, ifile13, ifile14, ifile15, ifile16, ifile17, ifile18, ifile19, ifile20, ifile_sig20, ifile_sig20APV, ifile_sig100, ifile_sig100APV, ifile_sig125, ifile_sig125APV, ifile_sig150, ifile_sig150APV, ofile)
	print("Kinematic Drawing Finished")
