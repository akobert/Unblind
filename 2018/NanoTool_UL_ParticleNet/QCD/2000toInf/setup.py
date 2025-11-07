#import fileinput

if __name__ == "__main__":
    allFiles = open("input.txt", "r")

    for process in range(268):
    	template = open("/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2018/NanoTool_UL_ParticleNet/nano_Sample.py", "r")
        newFile = open("QCD2000toInf_" + str(process) + ".py", "a+")
       	readLine = allFiles.readline()
	oldline1 = "files = [\"/cms/xaastorage/NanoAOD/2018/JUNE19/UL/EGamma_RunA/branch_present/jetToolbox_dataA2018_0.root\", str(1.0), 1]"
	newline1 = "files = [\""+str(readLine[:-1])+"\", str(59.82 * 25200.0/5720156.0 * (287.0/268.0)), 1, \"QCD\"]"
	
	oldline2 = "fname = \"DataA_present_UL_0\""
	newline2 = "fname = \"QCD2000toInf_UL_nano_"+str(process)+"\""

	for line in template:
		newFile.write(line.replace(oldline1, newline1).replace(oldline2, newline2))
 
	newFile.close()
	template.close()
