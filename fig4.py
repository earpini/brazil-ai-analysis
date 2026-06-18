from common import *
act=f'shape=box,style="rounded,filled",fillcolor="white",color="{STROKE}",penwidth=1.3,margin="0.14,0.09",fontname="{FONT}",fontsize=10,fontcolor="{INK}"'
client=f'shape=box,style="rounded,filled",fillcolor="{GREEN_FILL}",color="{GREEN}",penwidth=1.9,margin="0.16,0.10",fontname="Helvetica-Bold",fontsize=10.5,fontcolor="{GREEN}"'
ext=f'shape=box,style="rounded,filled,dashed",fillcolor="{BLUE_FILL}",color="{BLUE}",penwidth=1.4,margin="0.14,0.09",fontname="{FONT}",fontsize=10,fontcolor="{INK}"'
el=f'fontname="{FONT}",fontsize=8.2,fontcolor="#404852",color="{EDGE}",arrowsize=0.55,penwidth=0.9'
def pos(x,y): return f'pos="{x},{y}!"'

dot=f'''graph R {{
layout=neato; bgcolor="white"; overlap=true; splines=true;
node[{act}]; edge[{el}];
CLIENT[label="Federal government\\n(Presidency / Casa Civil)",{client},{pos(0,0)}];
MCTI[label="MCTI\\n(science & HPC)",{pos(-4.6,2.2)}];
ANPD[label="ANPD\\n(AI/data regulator)",{pos(-1.7,3.7)}];
CON[label="National Congress",{pos(1.5,3.8)}];
JUD[label="Judiciary\\n(STF \u00b7 TSE)",{pos(4.4,2.5)}];
TECH[label="Big Tech platforms",{ext},{pos(5.2,0.3)}];
ECON[label="MDIC \u00b7 Fazenda \u00b7 BNDES\\n(economic bloc)",{pos(4.3,-2.0)}];
ITA[label="Itamaraty / MRE\\n(diplomacy)",{pos(-0.2,-3.2)}];
GS[label="Middle-power\\npartners",{pos(-0.3,-5.4)}];
GP[label="Great powers\\n(US \u00b7 China)",{ext},{pos(-5.4,-0.8)}];

MCTI--CLIENT[label="PBIA, compute",dir=forward];
CLIENT--MCTI[label="funding (FNDCT)",dir=forward];
ANPD--CLIENT[label="regulation\\n(pending SIA)",dir=forward];
CON--ANPD[label="mandate (PL 2338)",dir=forward];
CON--CLIENT[label="legislation, veto",dir=forward];
JUD--CLIENT[label="constitutional\\nlimits",dir=forward];
JUD--TECH[label="liability,\\ncourt orders",dir=forward];
TECH--CLIENT[label="services, infra, tax",dir=forward];
CLIENT--TECH[label="market access,\\nregulation",dir=forward];
ECON--CLIENT[label="finance, REDATA",dir=forward];
ECON--TECH[label="datacentre deals",dir=both];
ITA--CLIENT[label="diplomatic reach",dir=forward];
GS--ITA[label="coalition support,\\nlegitimacy",dir=forward];
ITA--GS[label="convening, agenda",dir=forward];
GP--CLIENT[label="compute, chips, models",dir=forward];
CLIENT--GP[label="minerals, energy,\\nmarket access",dir=forward];
GP--CLIENT[label="coercion: tariffs,\\nexport controls",dir=forward,color="{MINUS}",fontcolor="{MINUS}"];
}}'''
render(dot,"fig4_resource_dep")
