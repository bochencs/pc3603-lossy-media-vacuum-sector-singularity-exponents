"""Build a single paper from the six local proof modules. Run with Python 3, then pdflatex twice."""
from pathlib import Path
import re
base=Path(__file__).resolve().parent
modules=['PROOF','REALIZATION','COMPUTABILITY','STRICT','SECTORS','GAP']
out=[r"""\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage[a4paper,textwidth=166mm,top=22mm,bottom=23mm]{geometry}
\usepackage{amsmath,amssymb,lmodern,microtype,xcolor}
\definecolor{ink}{RGB}{26,66,87}
\definecolor{sea}{RGB}{13,100,116}
\usepackage[colorlinks=true,urlcolor=sea,linkcolor=sea,
pdftitle={A sharp exponent formula for two lossy phases}]{hyperref}
\setlength{\parindent}{1.15em}
\setlength{\parskip}{1.2pt plus 0.7pt}
\setlength{\emergencystretch}{2.1em}
\setlength{\headheight}{14pt}
\allowdisplaybreaks[2]
\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\pagestyle{myheadings}
\begin{document}"""]
for no,name in enumerate(modules,1):
    src=(base/(name+'.md')).read_text().splitlines()
    title=src[0][2:]
    if no>1:out.append(r'\clearpage')
    out.append(r'\phantomsection\pdfbookmark[1]{'+title+'}{'+name+r'}\hypertarget{part'+name+r'}{}')
    out.append(r'\markboth{}{\footnotesize\textcolor{ink}{PC-3603 \quad / \quad PART '+str(no)+r' \quad / \quad '+name+r'}}')
    if no==1:out.append(r'\thispagestyle{plain}\linespread{.993}\selectfont\setlength{\abovedisplayskip}{9pt}\setlength{\belowdisplayskip}{9pt}')
    out.append(r'\noindent{\footnotesize\sffamily\textcolor{sea}{MATHEMATICAL PHYSICS \quad / \quad WORKING PAPER \quad / \quad PART '+str(no)+r' OF 6}}\par\smallskip')
    out.append(r'\noindent{\LARGE\bfseries\color{ink}'+title+r'\par}\smallskip\noindent')
    if no==3:out.append(r'\linespread{0.953}\selectfont\setlength{\abovedisplayskip}{7pt}\setlength{\belowdisplayskip}{7pt}')
    if no==4:out.append(r'\linespread{0.94}\selectfont\setlength{\abovedisplayskip}{4pt}\setlength{\belowdisplayskip}{4pt}')
    if no==5:out.append(r'\linespread{1.01}\selectfont\setlength{\abovedisplayskip}{10pt}\setlength{\belowdisplayskip}{10pt}')
    display=item=False
    for t in src[1:]:
        if t=='$$':
            t=r'\]' if display else r'\['
            display=not display
        if t.startswith("## "):
            t=r"\section*{\color{ink}"+t[3:]+"}"
        if t.startswith("* "):
            if not item:
                out.append(r"\begin{itemize}\setlength{\itemsep}{2pt}")
                item=True
            t=r"\item "+t[2:]
        elif item:
            out.append(r"\end{itemize}")
            item=False
        def local(m):
            target=m[2]
            return (r'\hyperlink{part'+target+'}{'+m[1]+'}') if target in modules else m[1]
        t=re.sub(r'\[([^\]]+)\]\(([A-Za-z0-9_]+)\.(?:md|json)\)',local,t)
        t=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda m:r"\href{"+m[2]+"}{"+m[1]+"}",t)
        t=re.sub(r"\*\*([^*]+)\*\*",lambda m:r"\textbf{"+m[1]+"}",t)
        t=t.replace("#",r"\#")
        out.append(t)
    assert not display and not item
out.append(r'\end{document}')
(base/'paper.tex').write_text('\n'.join(out)+'\n')

