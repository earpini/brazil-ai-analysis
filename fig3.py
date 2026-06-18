from common import *
mean=f'shape=box,style="filled",fillcolor="white",color="{STROKE}",penwidth=1.2,margin="0.10,0.06",fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
crit=f'shape=box,style="rounded,filled",fillcolor="{OCHRE_FILL}",color="{OCHRE}",penwidth=1.3,margin="0.10,0.06",fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
crit6=f'shape=box,style="rounded,filled",fillcolor="{GREEN_FILL}",color="{GREEN}",penwidth=1.6,margin="0.10,0.06",fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
ext =f'shape=ellipse,style="filled,dashed",fillcolor="{BLUE_FILL}",color="{BLUE}",penwidth=1.3,fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
intf=f'shape=ellipse,style="filled",fillcolor="white",color="{STROKE}",penwidth=1.0,fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
sef=f'shape=ellipse,style="filled",fillcolor="#eef5f0",color="{GREEN}",penwidth=1.2,fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
P=f'label="+",fontcolor="{PLUS}",fontsize=12,fontname="Helvetica-Bold"'
M=f'label="\u2212",fontcolor="{MINUS}",fontsize=13,fontname="Helvetica-Bold"'
ec=f'color="{EDGE}",arrowsize=0.6,penwidth=0.9'
LP=f'label="+",fontcolor="{MINUS}",fontsize=12,fontname="Helvetica-Bold",color="{MINUS}",penwidth=1.8,arrowsize=0.7'
LM=f'label="\u2212  accommodation trap",fontcolor="{MINUS}",fontsize=10,fontname="Helvetica-BoldOblique",color="{MINUS}",penwidth=1.8,arrowsize=0.7'

dot=f'''digraph S {{
rankdir=LR; bgcolor="white"; splines=true; nodesep=0.20; ranksep=0.70;
node[{intf}]; edge[{ec}];
node[{mean}];
m1[label="M1 Condition inbound\\ncapital on sovereignty"];
m2[label="M2 Lead a coalition\\nof middle powers"];
m3[label="M3 Build TFFF-style\\nAI capacity facility"];
m4[label="M4 Wield market & judicial\\npower over Big Tech"];
m5[label="M5 Pursue tech\\nself-sufficiency (autarky)"];
node[{crit}];
C1[label="C1 Strategic\\nleverage"]; C2[label="C2 Coalition\\nstrength"];
C3[label="C3 Retaliation\\nexposure"]; C4[label="C4 Tech\\ndependency"];
C5[label="C5 Governance\\ncoherence"];
C6[label="C6 Socio-environ. &\\nsovereignty integrity",{crit6}];
node[{ext}];
X1[label="X1 US\u2013China\\ntech rivalry"]; X2[label="X2 Frontier AI &\\ncompute demand"];
X3[label="X3 Global minerals\\n& energy demand"];
node[{intf}];
IC[label="inbound\\ninfra capital"]; SC[label="sovereign\\ncompute capacity"];
MB[label="mineral & energy\\nbargaining power"]; MC[label="multilateral\\ncredibility"];
CO[label="coalition\\ncohesion"]; BT[label="Big Tech\\ncompliance"];
GP[label="great-power\\ncoercion"]; FR[label="foreign model /\\ncompute reliance"];
RC[label="regulatory\\nclarity"];
FP[label="mining & datacentre\\nfootprint",{sef}];
SE[label="socio-environmental\\nlicence",{sef}];

m1->IC[{M}]; m1->FR[{M}]; m1->SC[{P}]; m1->SE[{P}];
m2->CO[{P}]; m2->MC[{P}];
m3->CO[{P}]; m3->MC[{P}]; m3->SC[{P}]; m3->SE[{P}];
m4->BT[{P}]; m4->GP[{P}]; m4->RC[{M}];
m5->SC[{P}]; m5->FR[{M}]; m5->CO[{M}]; m5->FP[{P}];
X1->GP[{P}]; X1->MB[{P}];
X2->FR[{P}]; X2->IC[{P}];
X3->MB[{P}]; X3->IC[{P}];
IC->SC[{P}]; IC->FR[{P}]; IC->FP[{P}];
MB->FP[{P}];
FP->SE[{M}];
SE->C6[{P}];
SC->C4[{M}]; SC->C1[{P}];
MB->C1[{P}];
MC->CO[{P}]; MC->C2[{P}];
CO->C2[{P}]; CO->C1[{P}];
BT->C1[{P}];
GP->C3[{P}];
FR->C4[{P}]; FR->C6[{M}];
RC->C5[{P}];
CO->GP[{LP}]; GP->CO[{LM}];
{{rank=same; m1;m2;m3;m4;m5;}}
{{rank=same; C1;C2;C3;C4;C5;C6;}}
{{rank=same; X1;X2;X3;}}
}}'''
render(dot,"fig3_system")
