import ROOT
RDF = ROOT.ROOT.RDataFrame
#ROOT.ROOT.EnableImplicitMT()
from ROOT import *
import sys,os

sys.path.insert(1, '/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2018/NanoTool_UL_ParticleNet/')
from Analysis_Processor_nano import *

if __name__ == "__main__":
	print("Starting Run")


	#files = [["/cms/xaastorage/NanoAOD/2018/JUNE19/UL/EGamma_RunA/branch_present", str(1.0), 1],["/cms/xaastorage/NanoAOD/2018/JUNE19/UL/EGamma_RunA/branch_missing", str(1.0), 2], ["/cms/xaastorage/NanoAOD/2018/JUNE19/UL/EGamma_RunB/", str(1.0), 1], ["/cms/xaastorage/NanoAOD/2018/JUNE19/UL/EGamma_RunC/", str(1.0), 1], ["/cms/xaastorage/NanoAOD/2018/JUNE19/UL/EGamma_RunD/", str(1.0), 1]]
	files = ["/cms/xaastorage/NanoAOD/2018/JUNE19/UL/EGamma_RunA/branch_present/jetToolbox_dataA2018_0.root", str(1.0), 1]



        includes =      '''
                        #include <boost/property_tree/ptree.hpp>
                        #include <boost/property_tree/json_parser.hpp>
                        #include <vector>
                        #include <stdexcept>
                        #include <string>
                        #include <algorithm>
                        #include <iostream>
                        #include <cmath>
                        #include "ROOT/RVec.hxx"

                        using namespace ROOT::VecOps;
                        using rvec_f = const RVec<float> &;
                        using rvec_b = const RVec<bool> &;
                        using rvec_i = const RVec<int> &;
                        using rvec_u = const RVec<unsigned int> &;

                        float GetByIndexF(int i, rvec_f THIS)   {return THIS[i];}
                        float GetByIndexI(int i, rvec_i THIS)   {return (float)THIS[i];}
                        float GetByIndexU(int i, rvec_u THIS)   {return (float)THIS[i];}
                        float GetByIndexB(int i, rvec_b THIS)   {if (THIS[i]) {return 1.0;} else {return 0.0;}}
                        '''


        ddt_code =      '''
                        //#include <cmath>
                        float rho(float pt, float msoft)
                        {
                                float r = log((msoft*msoft)/(pt*pt));
                                return r;
                        }
//                        float ddt(float pt, float msoft, float n2)
//                        {

//                                float r = rho(pt, msoft);

//                                int xbin = int(((r + 8.0)*2.0)+1.0);
//                                int ybin = int((pt/50.0)+1.0);

//                                return n2 - cutoff->GetBinContent(xbin, ybin);
//                        }
                        '''
        region_code = "float a=100; float b=300; float c=20; float d=35;"

        index_code =    '''
                        int jet_index_define(int nJet, RVec<float> pt, RVec<float> eta, RVec<float> msoft, RVec<float> jID)
                        {
                                for(int i=0; i<nJet; i++)
                                {
                                        if(pt[i]>120 && abs(eta[i])<2.4 && msoft[i]>0 && jID[i]>=2)
                                        {
                                                return i;
                                        }
                                }
                                return -1;
                        }

                        int photon_index_define(int nPho, RVec<float> pt, RVec<float> eta, RVec<float> pID)
                        {
                                for(int i=0; i<nPho; i++)
                                {
                                        if(pt[i]>120 && abs(eta[i])<1.44 && pID[i] >= 3)
                                        {
                                                return i;
                                        }
                                }
                                return -1;
                        }

                        int indexer(int index)
                        {
                                if(index >= 0)
                                {
                                        return index;
                                }
                                return 0;
                        }
                        '''
        dr_code =       '''
                        float deltaR(float eta1, float eta2, float phi1, float phi2)
                        {
                                float deta = abs(eta1 - eta2);
                                float dphi = abs(phi1 - phi2);
                                if(dphi > M_PI)
                                {
                                        dphi -= float(2*M_PI);
                                }
                                return sqrt(pow(deta, 2) + pow(dphi, 2));
                        }
                        '''
        cflow_code =    '''
                        bool PPT(RVec<float> ppt, int nPho)
                        {
                                for(int i=0; i<nPho; i++)
                                {
                                        if(ppt[i] >120)
                                        {
                                                return true;
                                        }
                                }
                                return false;
                        }
                        bool PETA(RVec<float> ppt, RVec<float> peta, int nPho)
                        {
                                for(int i=0; i<nPho; i++)
                                {
                                        if(abs(peta[i]) < 1.44 && ppt[i] >120)
                                        {
                                                return true;
                                        }
                                }
                                return false;
                        }
                        bool PID(RVec<float> ppt, RVec<float> peta, RVec<float> pID, int nPho)
                        {
                                for(int i=0; i<nPho; i++)
                                {
                                        if(abs(peta[i]) < 1.44 && ppt[i] >120 && pID[i] >= 3)
                                        {
                                                return true;
                                        }
                                }
                                return false;
                        }
                        bool JPT(RVec<float> jpt, int nJet)
                        {
                                for(int i=0; i<nJet; i++)
                                {
                                        if(jpt[i] >120)
                                        {
                                                return true;
                                        }
                                }
                                return false;
                        }
                        bool JETA(RVec<float> jpt, RVec<float> jeta, int nJet)
                        {
                                for(int i=0; i<nJet; i++)
                                {
                                        if(abs(jeta[i]) < 2.4 && jpt[i] >120)
                                        {
                                                return true;
                                        }
                                }
                                return false;
                        }
                        bool JID(RVec<float> jpt, RVec<float> jeta, RVec<float> jID, int nJet)
                        {
                                for(int i=0; i<nJet; i++)
                                {
                                        if(abs(jeta[i]) < 2.4 && jpt[i] >120 && jID[i] >= 2)
                                        {
                                                return true;
                                        }
                                }
                                return false;
                        }
                        bool JSOFT(RVec<float> jpt, RVec<float> jeta, RVec<float> jID, RVec<float> msoft, int nJet)
                        {
                                for(int i=0; i<nJet; i++)
                                {
                                        if(abs(jeta[i]) < 2.4 && jpt[i] >120 && jID[i] >= 2 && msoft[i] > 0)
                                        {
                                                return true;
                                        }
                                }
                                return false;
                        }


                        '''
        submass_code =  '''
                        float submass(float pt1, float eta1, float phi1, float m1, float pt2, float eta2, float phi2, float m2)
                        {
                                TLorentzVector v1 = TLorentzVector();
                                TLorentzVector v2 = TLorentzVector();

                                v1.SetPtEtaPhiM(pt1, eta1, phi1, m1);
                                v2.SetPtEtaPhiM(pt2, eta2, phi2, m2);

                                return (v1 + v2).M();

                        }
                        '''
        JMC_code =      '''
                        float JMC_corr(float sdm, float pt, float eta)
                        {
                                float x = sdm/pt;
                                float y = log(pt);
                                float z = eta;

				float corr = -1.7834749541285162+-0.983059933806503*z+-1.8563892509784858*pow(z,2)+1.0752912771086542*pow(z,3)+1.2846753756198757*pow(z,4)+-0.20188640200896543*pow(z,5)+-0.15801778213472287*pow(z,6)+1.0948002576934033*y+0.3254424183634396*y*z+0.5381395456629317*y*pow(z,2)+-0.3591565106790053*y*pow(z,3)+-0.3912537921118452*y*pow(z,4)+0.06843857631556546*y*pow(z,5)+0.04772942334086702*y*pow(z,6)+-0.09796039289038608*pow(y,2)+-0.026776205579214285*pow(y,2)*z+-0.03912593642319265*pow(y,2)*pow(z,2)+0.02990441441876114*pow(y,2)*pow(z,3)+0.029262177066039008*pow(y,2)*pow(z,4)+-0.005788774179141087*pow(y,2)*pow(z,5)+-0.0034870618257639707*pow(y,2)*pow(z,6)+16.78554962917511*x+17.149783193608027*x*z+27.957781364023912*x*pow(z,2)+-20.84830415964084*x*pow(z,3)+-19.07671288123752*x*pow(z,4)+3.849111535545852*x*pow(z,5)+2.7363562875053744*x*pow(z,6)+-7.002074694268078*x*y+-5.665608841196326*x*y*z+-8.313300533461742*x*y*pow(z,2)+6.9362116530350315*x*y*pow(z,3)+5.872180237178075*x*y*pow(z,4)+-1.295849415779447*x*y*pow(z,5)+-0.8511922217798027*x*y*pow(z,6)+0.6102050754847479*x*pow(y,2)+0.4656013737744953*x*pow(y,2)*z+0.614993255541826*x*pow(y,2)*pow(z,2)+-0.5753582754725102*x*pow(y,2)*pow(z,3)+-0.44511004876933136*x*pow(y,2)*pow(z,4)+0.1088793162595092*x*pow(y,2)*pow(z,5)+0.06498835676702441*x*pow(y,2)*pow(z,6)+-32.4468570729973*pow(x,2)+-77.87996137925388*pow(x,2)*z+-122.43093626697541*pow(x,2)*pow(z,2)+106.80940063915364*pow(x,2)*pow(z,3)+78.61925144971349*pow(x,2)*pow(z,4)+-19.900231044955554*pow(x,2)*pow(z,5)+-11.453134758778699*pow(x,2)*pow(z,6)+11.856880520046676*pow(x,2)*y+25.61403759726839*pow(x,2)*y*z+36.65447877201541*pow(x,2)*y*pow(z,2)+-35.3848977609497*pow(x,2)*y*pow(z,3)+-23.91572398110925*pow(x,2)*y*pow(z,4)+6.661515905980848*pow(x,2)*y*pow(z,5)+3.5222846574358275*pow(x,2)*y*pow(z,6)+-0.7645417265844969*pow(x,2)*pow(y,2)+-2.098172057771171*pow(x,2)*pow(y,2)*z+-2.744606232518705*pow(x,2)*pow(y,2)*pow(z,2)+2.924834104181727*pow(x,2)*pow(y,2)*pow(z,3)+1.7939832661913613*pow(x,2)*pow(y,2)*pow(z,4)+-0.5569537678504553*pow(x,2)*pow(y,2)*pow(z,5)+-0.26631698592095354*pow(x,2)*pow(y,2)*pow(z,6)+-56.70775624811456*pow(x,3)+118.8080645168513*pow(x,3)*z+162.05307585702093*pow(x,3)*pow(z,2)+-169.6404194997905*pow(x,3)*pow(z,3)+-93.90709591724305*pow(x,3)*pow(z,4)+31.59908100708583*pow(x,3)*pow(z,5)+13.460028223025287*pow(x,3)*pow(z,6)+24.699360430238475*pow(x,3)*y+-38.93582912441089*pow(x,3)*y*z+-48.24810635564105*pow(x,3)*y*pow(z,2)+56.03196949541796*pow(x,3)*y*pow(z,3)+27.591810538591577*pow(x,3)*y*pow(z,4)+-10.535719010132468*pow(x,3)*y*pow(z,5)+-3.9884871722313*pow(x,3)*y*pow(z,6)+-2.832004508952024*pow(x,3)*pow(y,2)+3.182636193438009*pow(x,3)*pow(y,2)*z+3.613538379457266*pow(x,3)*pow(y,2)*pow(z,2)+-4.62054361796138*pow(x,3)*pow(y,2)*pow(z,3)+-1.9942566166320936*pow(x,3)*pow(y,2)*pow(z,4)+0.8778801581548406*pow(x,3)*pow(y,2)*pow(z,5)+0.2891736087403878*pow(x,3)*pow(y,2)*pow(z,6);
	
                                return corr;
                        }

                        '''

        ROOT.gInterpreter.Declare(includes)
        ROOT.gInterpreter.Declare(dr_code)

        prompt_code =   '''
                        bool dir_prompt(int nGenPart, RVec<int> gen_status, RVec<int> gen_mother, RVec<int> gen_pdg, RVec<float> gen_phi, RVec<float> gen_eta)
                        {
                                for(int i=0; i < nGenPart; i++)
                                {
                                        if(gen_status[i] != 1 || (gen_mother[i] > 22 && gen_mother[i] != 2212))
                                        {
                                                continue;
                                        }
                                        //past this point are prompt photons
                                        for(int j=0; j < nGenPart; j++)
                                        {
                                                if(j == i) //if j is examined photon skip
                                                {
                                                        continue;
                                                }
                                                if((gen_pdg[j] <= 9 || gen_pdg[i] == 21) && gen_status[j] == 23)
                                                {
                                                        if(deltaR(gen_eta[i], gen_eta[j], gen_phi[i], gen_phi[j]) > .4)
                                                        {
                                                                return true;
                                                        }
                                                }
                                        }
                                }
                                return false;
                        }
                        '''
        ROOT.gInterpreter.Declare(prompt_code)


	match_code = 	'''
			RVec<int> ak4_match(int nJet, RVec<float> ak4_eta, RVec<float> ak4_phi, float eta, float phi, RVec<float> ak4_pt, RVec<float> btag) //now returns vector in decending order of b-tag score
			{
				RVec<int> match;
                                if(nJet == 0)
                                {
                                        match.push_back(-1);
                                        cout << "Empty Vector!" << endl;
                                        return match;
                                }
				for(int i=0; i<nJet; i++)
				{
					if(deltaR(ak4_eta[i], eta, ak4_phi[i], phi) > 0.8 && abs(ak4_eta[i]) < 2.4 && ak4_pt[i] > 30)
					{
						match.push_back(i);
					}
				}
                                if(match.size() == 0)
                                {
                                        match.push_back(-1);
                                        cout << "Empty Vector!" << endl;
                                        return match;
                                }

				//sort vector by b-tag score
				int temp = 0;
				for(int j=0; j<(match.size()-1); j++)
				{
					for(int k=0; k<(match.size()-j-1); k++)
					{
						temp = -1;
						if(btag[match[k]] < btag[match[k+1]])
						{
							temp = match[k];
							match[k] = match[k+1];
							match[k+1] = temp;
						}
					}
				}
				return match;
			}
			'''
        ak4_code =    	'''
                        RVec<float> ak4_ret(RVec<int> match, RVec<float> var)
                        {
                                RVec<float> match_var;
				if(match[0] == -1)
				{
					match_var.push_back(-1000); //default for empty match
					return match_var;
				}
                                for(int i=0; i<match.size(); i++)
                                {
					//cout << var[match[i]] << endl;
					match_var.push_back(var[match[i]]);
                                }

                                return match_var;
                        }
                        '''
	HT_code = 	'''
			float HT(RVec<float> pt, RVec<float> eta)
			{
				float ht = 0;
				
				for(int i=0; i<pt.size(); i++)
				{
					if(pt[i]>80 && abs(eta[i]) < 2.4)
					{
						ht += pt[i];
					}
				}
				return ht;
			}
			'''
	ROOT.gInterpreter.Declare(HT_code)
	HT_AK8_code = 	'''
			float HT_AK8(RVec<float> pt, RVec<float> eta)
			{
				float ht = 0;
				
				for(int i=0; i<pt.size(); i++)
				{
					if(pt[i]>120 && abs(eta[i]) < 2.4)
					{
						ht += pt[i];
					}
				}
				return ht;
			}
			'''
	ROOT.gInterpreter.Declare(HT_AK8_code)



	ROOT.gInterpreter.Declare(match_code)
	ROOT.gInterpreter.Declare(ak4_code)

        ROOT.gInterpreter.Declare(submass_code)
        ROOT.gInterpreter.Declare(ddt_code)
        ROOT.gInterpreter.Declare(region_code)
        ROOT.gInterpreter.Declare(index_code)
        ROOT.gInterpreter.Declare(cflow_code)
	ROOT.gInterpreter.Declare(JMC_code)

	
#	percentage = 10
	fname = "DataA_present_UL_0"
	#DataPro(files, fname, cut_hist, percentage)	
	DataPro(files, fname)	
	
	

	print("All Data Finished")
