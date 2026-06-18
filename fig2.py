from common import *
N=f'fontname="{FONT}",fontsize=11,fontcolor="{INK}"'
box=f'shape=box,style="rounded,filled",fillcolor="white",color="{STROKE}",penwidth=1.1,margin="0.14,0.08",{N}'
root=f'shape=box,style="rounded,filled",fillcolor="{GREEN_FILL}",color="{GREEN}",penwidth=1.8,margin="0.16,0.10",fontname="{FONT}",fontsize=12,fontcolor="{GREEN}"'
crit=f'shape=box,style="filled",fillcolor="{OCHRE_FILL}",color="{OCHRE}",penwidth=1.1,margin="0.13,0.07",fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
crit6=f'shape=box,style="filled",fillcolor="{GREEN_FILL}",color="{GREEN}",penwidth=1.6,margin="0.13,0.07",fontname="{FONT}",fontsize=9.5,fontcolor="{INK}"'
defl=f'color="{EDGE}",arrowhead=none,penwidth=1.0'
dash=f'color="{OCHRE}",arrowhead=none,penwidth=1.0,style=dashed'
dash6=f'color="{GREEN}",arrowhead=none,penwidth=1.2,style=dashed'

dot=f'''digraph O {{
rankdir=TB; bgcolor="white"; nodesep=0.24; ranksep=0.5;
node[{box}]; edge[{defl}];
ROOT[label="Effective AI leverage for Brazil,\\nbounded by the national project",{root}];
o1[label="Strong strategic\\nleverage"];
o2[label="Broad coalition\\nsupport"];
o3[label="Limited great-power\\nretaliation"];
o4[label="Reduced technological\\ndependency"];
o5[label="Coherent domestic\\ngovernance"];
o6[label="Consistent with national\\ncommitments"];
ROOT->o1; ROOT->o2; ROOT->o3; ROOT->o4; ROOT->o5; ROOT->o6;

c1[label="C1  Strategic leverage\\n[% inbound CapEx under\\nsovereignty terms]",{crit}];
c2[label="C2  Coalition strength\\n[no. of aligned states\\nin a Brazil-led bloc]",{crit}];
c3[label="C3  Retaliation exposure\\n[US$ bn trade/tech\\nvalue at risk]",{crit}];
c4[label="C4  Tech dependency\\n[% foreign compute &\\nfrontier-model reliance]",{crit}];
c5[label="C5  Governance coherence\\n[no. of overlapping\\nAI authorities, inverse]",{crit}];
c6[label="C6  Socio-environmental &\\nsovereignty integrity\\n[Plano Clima, ILO 169,\\nwater, just transition]",{crit6}];
o1->c1[{dash}]; o2->c2[{dash}]; o3->c3[{dash}]; o4->c4[{dash}]; o5->c5[{dash}]; o6->c6[{dash6}];
{{rank=same; o1;o2;o3;o4;o5;o6;}}
{{rank=same; c1;c2;c3;c4;c5;c6;}}
}}'''
render(dot,"fig2_objectives_tree")
