from common import *
box = f'shape=box,style="rounded,filled",fillcolor="white",color="{STROKE}",penwidth=1.1,margin="0.14,0.09",fontname="{FONT}",fontsize=11,fontcolor="{INK}"'
top = f'shape=box,style="rounded,filled",fillcolor="{GREY_FILL}",color="{STROKE}",penwidth=1.3,margin="0.16,0.10",fontname="{FONT}",fontsize=11,fontcolor="{INK}"'
foc = f'shape=box,style="rounded,filled",fillcolor="white",color="{GREEN}",penwidth=2.0,margin="0.14,0.10",fontname="{FONT}",fontsize=11,fontcolor="{GREEN}"'
bnd = f'shape=box,style="rounded,filled",fillcolor="{GREEN_FILL}",color="{GREEN}",penwidth=1.3,margin="0.14,0.10",fontname="{FONT}",fontsize=11,fontcolor="{INK}"'
adv = f'shape=box,style="rounded,filled",fillcolor="{BLUE_FILL}",color="{BLUE}",penwidth=1.2,margin="0.14,0.10",fontname="{FONT}",fontsize=11,fontcolor="{INK}"'
e   = f'color="{EDGE}",arrowsize=0.65,penwidth=1.0'

def L(main, tag=None, tagcolor=OCHRE):
    s = "<br/>".join(main)
    if tag:
        s += f'<br/><font point-size="8" color="{tagcolor}">{tag}</font>'
    return f"label=<{s}>"

dot = f'''digraph M {{
rankdir=BT; bgcolor="white"; splines=true; nodesep=0.16; ranksep=0.55;
node[{box}]; edge[{e}];

FUND[{L(["Provide a prosperous, sovereign and","secure future for Brazilians"])},{top}];

O1[{L(["Neo-industrialisation &amp;","productive sovereignty"],"advanced \u00b7 AI-modernised industry")},{adv}];
O2[{L(["Ecological transformation &amp;","just climate leadership"],"bounds the strategy (C6)")},{bnd}];
O3[{L(["Technological, digital &amp;","data sovereignty"],"focal \u00b7 agency over Brazil\u2019s AI future")},{foc}];
O4[{L(["Social inclusion &amp; the end","of hunger and inequality"],"bounds the strategy (C6)")},{bnd}];
O5[{L(["Energy transition as","a development asset"],"advanced \u00b7 clean-grid leverage")},{adv}];
O6[{L(["National sovereignty &amp;","autonomous foreign policy"],"advanced \u00b7 coalition leverage")},{adv}];

CAP[{L(["Build sovereign","AI capacity"],"PBIA \u00b7 ENCTI \u00b7 Nuvem Soberana")}];
GOV[{L(["Govern AI and","contain its harms"],"PL 2338 \u00b7 ANPD \u00b7 TSE")}];
LEV[{L(["Build international AI","leverage and coalitions"],"Itamaraty \u00b7 BRICS/G20 \u00b7 TFFF")},{foc}];

c1[{L(["Expand sovereign compute","(supercomputing, GPUs)"],"PBIA Axis 1 \u00b7 Santos Dumont")}];
c2[{L(["Develop domestic models,","data &amp; talent"],"PBIA Axis 2 \u00b7 LLMs PT")}];
c3[{L(["Leverage clean energy &amp;","datacentre siting"],"REDATA \u00b7 PNE \u00b7 Comb. do Futuro")}];
g1[{L(["Enact risk-based AI","law (PL 2338/2023)"],"Senado/C\u00e2mara")}];
g2[{L(["Regulate platforms &amp;","protect elections"],"STF \u00b7 TSE")}];
g3[{L(["Protect rights,","labour &amp; creators"],"transi\u00e7\u00e3o justa")}];

m1[{L(["M1  Condition inbound","capital on sovereignty terms"],"REDATA \u00b7 Pr\u00f3-Minerais \u00b7 PL 2780")}];
m2[{L(["M2  Lead a middle-power /","outside-frontier coalition"],"Itamaraty \u00b7 BRICS \u00b7 G20")}];
m3[{L(["M3  Build a TFFF-style","AI capacity facility"],"TFFF model \u00b7 Fundo Clima")}];
m4[{L(["M4  Wield market &amp; judicial","power over Big Tech"],"Marco Civil/STF \u00b7 TSE")}];
m5[{L(["M5  Pursue unilateral tech","self-sufficiency (autarky)"],"NIB Mission 6 \u00b7 CEITEC\u2020")}];

O1->FUND; O2->FUND; O3->FUND; O4->FUND; O5->FUND; O6->FUND;
CAP->O3; GOV->O3; LEV->O3;
c1->CAP; c2->CAP; c3->CAP;
g1->GOV; g2->GOV; g3->GOV;
m1->LEV; m2->LEV; m3->LEV; m4->LEV; m5->LEV;
{{rank=same; O1; O2; O3; O4; O5; O6;}}
{{rank=same; CAP; GOV; LEV;}}
}}'''
render(dot,"fig1_means_ends")
