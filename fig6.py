from common import *
# Figure 6 - multi-actor influence diagram. Built on the Figure 3 system map,
# but each instrument (M1..M6) is colour-coded by its lead actor, and the means
# fan into seven criteria (C1..C7, C7 = peer-capacity gains from the coalition).
TEAL, TEAL_FILL = "#1f6b73", "#d4e9ea"   # gs = middle-power partner actor colour
PURP, PURP_FILL = "#5b4b8a", "#e4dff0"   # market / judicial actor
SEF_FILL = "#eef5f0"                      # socio-environmental licence node

def mbox(stroke, fill):
    return (f'shape=box,style="filled",fillcolor="{fill}",color="{stroke}",'
            f'penwidth=1.7,margin="0.12,0.07",fontname="Helvetica-Bold",'
            f'fontsize=9.5,fontcolor="{stroke}"')
m_blue  = mbox(BLUE, BLUE_FILL)     # m1  inbound-capital conditioning
m_teal  = mbox(TEAL, TEAL_FILL)     # m2, m3  coalition / facility (gs partners)
m_purp  = mbox(PURP, PURP_FILL)     # m4  market & judicial power
m_ochre = mbox(OCHRE, OCHRE_FILL)   # m6  shared compute & data commons

crit =f'shape=box,style="rounded,filled",fillcolor="{OCHRE_FILL}",color="{OCHRE}",penwidth=1.3,margin="0.10,0.06",fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
crit6=f'shape=box,style="rounded,filled",fillcolor="{GREEN_FILL}",color="{GREEN}",penwidth=1.6,margin="0.10,0.06",fontname="{FONT}",fontsize=9.5,fontcolor="{GREEN}"'
crit7=f'shape=box,style="rounded,filled",fillcolor="{OCHRE_FILL}",color="{OCHRE}",penwidth=1.3,margin="0.10,0.06",fontname="{FONT}",fontsize=9.5,fontcolor="{OCHRE}"'
ext =f'shape=ellipse,style="filled,dashed",fillcolor="{BLUE_FILL}",color="{BLUE}",penwidth=1.3,fontname="{FONT}",fontsize=9,fontcolor="{INK}"'
intf=f'shape=ellipse,style="filled",fillcolor="white",color="{STROKE}",penwidth=1.2,fontname="{FONT}",fontsize=9,fontcolor="{INK}"'
sef =f'shape=ellipse,style="filled",fillcolor="{SEF_FILL}",color="{GREEN}",penwidth=1.2,fontname="{FONT}",fontsize=9,fontcolor="{INK}"'
P=f'label="+",fontcolor="{PLUS}",fontsize=12,fontname="Helvetica-Bold"'
M=f'label="−",fontcolor="{MINUS}",fontsize=13,fontname="Helvetica-Bold"'
ec=f'color="{EDGE}",arrowsize=0.6,penwidth=0.9'
LP=f'label="+",fontcolor="{MINUS}",fontsize=12,fontname="Helvetica-Bold",color="{MINUS}",penwidth=1.8,arrowsize=0.7'
LM=f'label="−  accommodation trap",fontcolor="{MINUS}",fontsize=10,fontname="Helvetica-BoldOblique",color="{MINUS}",penwidth=1.8,arrowsize=0.7'

dot=f'''digraph S6 {{
rankdir=LR; bgcolor="white"; splines=true; nodesep=0.20; ranksep=0.70;
node[{intf}]; edge[{ec}];
m1[label="M1 Condition inbound\\ncapital on sovereignty",{m_blue}];
m2[label="M2 Lead a coalition\\nof middle powers",{m_teal}];
m3[label="M3 Build TFFF-style\\nAI capacity facility",{m_teal}];
m4[label="M4 Wield market & judicial\\npower over Big Tech",{m_purp}];
m6[label="M6 Pool a shared compute\\n& data commons",{m_ochre}];

C1[label="C1 Strategic\\nleverage",{crit}]; C2[label="C2 Coalition\\nstrength",{crit}];
C3[label="C3 Retaliation\\nexposure",{crit}]; C4[label="C4 Tech\\ndependency",{crit}];
C5[label="C5 Governance\\ncoherence",{crit}];
C6[label="C6 Socio-env. &\\nsovereignty integrity",{crit6}];
C7[label="C7 Peer capacity\\ngains",{crit7}];

X1[label="X1 US–China\\nrivalry",{ext}]; X2[label="X2 Frontier AI &\\ncompute demand",{ext}];
X3[label="X3 Minerals &\\nenergy demand",{ext}];

IC[label="inbound\\ninfra capital"]; SC[label="sovereign\\ncompute"];
FR[label="foreign-model\\nreliance"]; MC[label="multilateral\\ncredibility"];
CO[label="coalition\\ncohesion"]; RG[label="regional\\ncapacity"];
BT[label="Big Tech\\ncompliance"]; GP[label="great-power\\ncoercion"];
RC[label="regulatory\\nclarity"]; MB[label="mineral & energy\\nbargaining power"];
SE[label="socio-environmental\\nlicence",{sef}];

m1->IC[{M}]; m1->SC[{P}]; m1->FR[{M}]; m1->SE[{P}];
m2->MC[{P}]; m2->CO[{P}];
m3->MC[{P}]; m3->CO[{P}]; m3->RG[{P}]; m3->SE[{P}];
m4->BT[{P}]; m4->GP[{P}]; m4->RC[{M}];
m6->SC[{P}]; m6->CO[{P}]; m6->RG[{P}];
X1->MB[{P}]; X1->GP[{P}];
X2->IC[{P}]; X2->FR[{P}];
X3->IC[{P}]; X3->MB[{P}];
IC->SC[{P}]; IC->FR[{P}]; IC->SE[{M}];
SC->C1[{P}]; SC->C4[{M}];
MB->C1[{P}]; MB->SE[{M}];
MC->C2[{P}]; MC->CO[{P}];
CO->C1[{P}]; CO->C2[{P}]; CO->GP[{LP}];
BT->C1[{P}];
GP->C3[{P}]; GP->CO[{LM}];
FR->C4[{P}]; FR->C6[{M}];
RC->C5[{P}];
RG->C4[{M}]; RG->C7[{P}];
SE->C6[{P}];
{{rank=same; m1;m2;m3;m4;m6;}}
{{rank=same; C1;C2;C3;C4;C5;C6;C7;}}
{{rank=same; X1;X2;X3;}}
}}'''
render(dot,"fig6_multiactor")
