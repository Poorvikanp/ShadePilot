import json, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
r=json.load(open("results.json")); k=list(r); x=np.arange(len(k)); w=.38
lab=[s.replace(" (","\n(").replace("cal tiles","cal.") for s in k]
fig,ax=plt.subplots(1,2,figsize=(13,4.4))
ax[0].bar(x-w/2,[r[i]["by_eye"]["pass_within_2"]*100 for i in k],w,label="By-eye loop (modelled)",color="#999")
ax[0].bar(x+w/2,[r[i]["shadepilot"]["pass_within_2"]*100 for i in k],w,label="ShadePilot",color="#1f77b4")
ax[0].set_xticks(x);ax[0].set_xticklabels(lab,fontsize=7);ax[0].set_ylabel("% changeovers passing within 2 rounds");ax[0].legend(fontsize=8)
ax[1].bar(x-w/2,[r[i]["live_tiles_by_eye"] for i in k],w,color="#999");ax[1].bar(x+w/2,[r[i]["live_tiles_shadepilot"] for i in k],w,color="#1f77b4")
ax[1].set_xticks(x);ax[1].set_xticklabels(lab,fontsize=7);ax[1].set_ylabel("Live tiles printed+fired per changeover")
plt.suptitle("SYNTHETIC simulation, 400 changeovers per scenario. Not client data.",fontsize=9);plt.tight_layout();plt.savefig("results.png",dpi=140)
