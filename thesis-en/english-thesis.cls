%% English, left-to-right thesis layout.
%% Mirrors the University of Tehran Latin title and abstract pages from
%% tehran-thesis without loading xepersian, bidi, or Persian fonts.
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{english-thesis}[2026/12/06 English LTR UT bachelor thesis]

\LoadClass[12pt,a4paper,oneside]{book}

\RequirePackage[a4paper,top=40mm,bottom=40mm,outer=25mm,inner=35mm]{geometry}
\RequirePackage{fontspec}
\RequirePackage{graphicx}
\RequirePackage{amsmath,amssymb,amsthm}
\RequirePackage{booktabs,longtable,tabularx,tabulary}
\RequirePackage{setspace}
\RequirePackage{xcolor}
\RequirePackage{tikz}
\RequirePackage{algorithm}
\RequirePackage{algorithmic}
\RequirePackage{fancyhdr}
\RequirePackage{tocloft}
\RequirePackage[nottoc]{tocbibind}
\RequirePackage{indentfirst}
\RequirePackage{caption}
\RequirePackage[hidelinks,unicode=true]{hyperref}

\setmainfont[
  Path=font/,
  Extension=.ttf,
  UprightFont=LiberationSerif-Regular,
  BoldFont=LiberationSerif-Bold,
  ItalicFont=LiberationSerif-Italic,
  BoldItalicFont=LiberationSerif-BoldItalic
]{LiberationSerif}

\onehalfspacing
\theoremstyle{definition}
\newtheorem{definition}{Definition}
\graphicspath{{img/}}

\newcommand{\lr}[1]{#1}

\newcommand{\latinuniversity}[1]{\gdef\@latinuniversity{#1}}
\newcommand{\latincollege}[1]{\gdef\@latincollege{#1}}
\newcommand{\latinfaculty}[1]{\gdef\@latinfaculty{#1}}
\newcommand{\latindepartment}[1]{\gdef\@latindepartment{#1}}
\newcommand{\latinsubject}[1]{\gdef\@latinsubject{#1}}
\newcommand{\latinfield}[1]{\gdef\@latinfield{#1}}
\newcommand{\latintitle}[1]{\gdef\@latintitle{#1}}
\newcommand{\firstlatinsupervisor}[1]{\gdef\@firstlatinsupervisor{#1}}
\newcommand{\latinname}[1]{\gdef\@latinname{#1}}
\newcommand{\latinsurname}[1]{\gdef\@latinsurname{#1}}
\newcommand{\latinthesisdate}[1]{\gdef\@latinthesisdate{#1}}
\newcommand{\latinkeywords}[1]{\gdef\@latinkeywords{#1}}
\newcommand{\enabstract}[1]{\long\gdef\@enabstract{#1}}

\def\latinby{By:}
\font\latintitlefont=cmssbx10 scaled 2300

\gdef\glossary@items{}
\newcommand{\newword}[4]{%
  \expandafter\gdef\csname glsname@#1\endcsname{#2}%
  \g@addto@macro\glossary@items{\item[#2]}%
}
\newcommand{\setglsplural}[2]{\expandafter\gdef\csname glspl@#1\endcsname{#2}}
\newcommand{\gls}[1]{%
  \ifcsname glsname@#1\endcsname
    \csname glsname@#1\endcsname
  \else
    \ClassError{english-thesis}{Unknown glossary key #1}{}%
  \fi
}
\newcommand{\glspl}[1]{%
  \ifcsname glspl@#1\endcsname
    \csname glspl@#1\endcsname
  \else
    \gls{#1}%
  \fi
}

\renewcommand{\algorithmicrequire}{\textbf{Require:}}
\renewcommand{\algorithmicensure}{\textbf{Ensure:}}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\leftmark}
\fancyhead[R]{\footnotesize\thepage}
\renewcommand{\headrulewidth}{0.75pt}
\renewcommand{\chaptermark}[1]{\markboth{\@chapapp~\thechapter:\ #1}{}}
\setlength{\headheight}{15.1pt}

\renewcommand\cftchappresnum{\chaptername~}
\renewcommand\cftchapaftersnum{:}
\newlength\mylenchp
\settowidth\mylenchp{\cftchapfont\cftchappresnum\cftchapaftersnum}
\addtolength\mylenchp{\cftchapnumwidth}
\setlength\cftchapnumwidth{\mylenchp}

\newcommand{\EnglishTitlePage}{%
  \clearpage
  \thispagestyle{empty}
  \begin{titlepage}
    \vspace{-10mm}
    \noindent
    \hskip-1cm
    \makebox[\dimexpr\textwidth+2cm\relax][c]{%
      \begin{minipage}{5cm}
        \centering
        \includegraphics[height=4cm]{eng-logo-en}
      \end{minipage}%
      \begin{minipage}{\dimexpr\linewidth-8cm\relax}
        \begin{center}
          \begin{onehalfspacing}
            {\normalsize\bfseries\@latinuniversity\\}
            {\normalsize\bfseries\@latincollege\\}
            {\large\bfseries\@latinfaculty\\}
            {\large\bfseries\@latindepartment\\}
          \end{onehalfspacing}
        \end{center}
      \end{minipage}%
      \begin{minipage}{5cm}
        \centering
        \includegraphics[height=4cm]{logo-en}
      \end{minipage}%
    }
    \centering
    \vskip 1.5cm
    {\Huge\latintitlefont\bfseries\@latintitle\par}
    \vskip 15mm
    {\large Bachelor of Science Thesis\\in \@latinsubject\par}
    \vskip 15mm
    {\bfseries\latinby\par}
    {\Large\bfseries\@latinname\ \@latinsurname\par}
    \vskip 15mm
    {\large Supervisor:\par}
    {\Large\bfseries\@firstlatinsupervisor\par}
    \vskip 1cm
    {\@latinthesisdate\par}
    \vfill
  \end{titlepage}
}

\newcommand{\EnglishAbstractPage}{%
  \clearpage
  \thispagestyle{empty}
  \section*{Abstract}
  \@enabstract
  \par\noindent
  \paragraph{Keywords}
  \@latinkeywords
  \clearpage
}

\newcommand{\PrintEnglishGlossary}{%
  \chapter*{Glossary}
  \addcontentsline{toc}{chapter}{Glossary}
  \begin{description}
    \glossary@items
  \end{description}
}

\AtBeginDocument{%
  \hypersetup{
    pdftitle={\@latintitle},
    pdfauthor={\@latinname\ \@latinsurname},
    pdfsubject={Thesis in \@latinsubject},
    pdfkeywords={\@latinkeywords}
  }
}
