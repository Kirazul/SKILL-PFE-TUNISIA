%% tnpfe.cls — Classe LaTeX pour rapports de PFE / PFA / stage des établissements tunisiens
%% Moteur : XeLaTeX (ou Tectonic). Overleaf : Menu > Compiler > XeLaTeX.
%%
%% Principe : la classe ne connaît aucune école. Toute la mise en page (marges, interligne,
%% position du numéro de page, en-tête, légendes, style de chapitre, page de garde...)
%% est pilotée par des clés \pfeset{...} écrites dans config/projet.tex par le skill,
%% à partir de data/ecoles.json. Les valeurs par défaut = profil commun tunisien
%% (A4, Times 12, interligne 1,5, marges 2,5 cm, numérotation décimale, légende
%% des tableaux au-dessus et des figures au-dessous).
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{tnpfe}[2026/12/19 v1.0 Rapport PFE tunisien]

%% ------------------------------------------------------------------ options de classe
\newif\if@pfe@en          \@pfe@enfalse
\newif\if@pfe@arabe       \@pfe@arabetrue
\newif\if@pfe@brouillon   \@pfe@brouillonfalse
\DeclareOption{english}{\@pfe@entrue}
\DeclareOption{francais}{\@pfe@enfalse}
\DeclareOption{sansarabe}{\@pfe@arabefalse}
\DeclareOption{brouillon}{\@pfe@brouillontrue}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{report}}
\ProcessOptions\relax
\LoadClass[a4paper,12pt,oneside]{report}

%% ------------------------------------------------------------------ paquets de base
\RequirePackage{etoolbox}
\RequirePackage{iftex}
\ifXeTeX\else\ifLuaTeX\else
  \ClassError{tnpfe}{Compilez avec XeLaTeX (ou LuaLaTeX / Tectonic)}
    {Sur Overleaf : Menu > Settings > Compiler > XeLaTeX.}
\fi\fi
\RequirePackage{pgfkeys}
\RequirePackage{xcolor}
\RequirePackage{graphicx}
\RequirePackage{geometry}
\RequirePackage{setspace}
\RequirePackage{fancyhdr}
\RequirePackage{lastpage}
\RequirePackage{titlesec}
\RequirePackage{titletoc}
\RequirePackage{caption}
\RequirePackage{subcaption}
\RequirePackage{float}
\RequirePackage{array,tabularx,longtable,booktabs,multirow,makecell,colortbl}
\RequirePackage{enumitem}
\RequirePackage{pdfpages}
\RequirePackage{pdflscape}
\RequirePackage{tikz}
\usetikzlibrary{positioning,shapes.geometric,shapes.misc,arrows.meta,calc,fit,backgrounds,decorations.pathreplacing,matrix}
\RequirePackage{pgfplots}
\pgfplotsset{compat=1.18}
\RequirePackage{amsmath}
\RequirePackage{fontspec}
\RequirePackage{unicode-math}
\RequirePackage{listings}
\RequirePackage{csquotes}
\RequirePackage{ragged2e}
\RequirePackage{needspace}

%% ------------------------------------------------------------------ langues
\if@pfe@en
  \RequirePackage[french,english,bidi=default]{babel}% la dernière langue est la principale
\else
  \RequirePackage[english,french,bidi=default]{babel}
\fi
\if@pfe@arabe
  \babelprovide[import]{arabic}
\fi
\frenchsetup{StandardLists=true,SmallCapsFigTabCaptions=false,CustomiseFigTabCaptions=false}

%% ------------------------------------------------------------------ polices
%% Times (TeX Gyre Termes) comme l'exigent la quasi-totalité des guides tunisiens.
\newcommand\pfe@police{times}
\setmainfont{texgyretermes}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,
  ItalicFont=*-italic,BoldItalicFont=*-bolditalic,Ligatures=TeX]
\setsansfont{texgyreheros}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,
  ItalicFont=*-italic,BoldItalicFont=*-bolditalic,Ligatures=TeX]
\setmonofont{DejaVuSansMono}[Extension=.ttf,BoldFont=*-Bold,ItalicFont=*-Oblique,BoldItalicFont=*-BoldOblique,Scale=0.85]
\setmathfont{texgyretermes-math.otf}
\if@pfe@arabe
  \babelfont[arabic]{rm}[Extension=.ttf,UprightFont=*-Regular,BoldFont=*-Bold,
    ItalicFont=*-Slanted,BoldItalicFont=*-BoldSlanted,Scale=1.15]{Amiri}
\fi

%% ------------------------------------------------------------------ clés \pfeset
\definecolor{pfeaccent}{HTML}{1F3864}
\newcommand\pfeset[1]{\pgfkeys{/pfe/.cd,#1}}
\newcommand\pfe@defkey[2]{%
  \expandafter\def\csname pfe@#1\endcsname{#2}%
  \pgfkeys{/pfe/#1/.code=\expandafter\def\csname pfe@#1\endcsname{##1}}}
\newcommand\pfeval[1]{\csname pfe@#1\endcsname}
\newcommand\pfeifempty[3]{\expandafter\ifx\csname pfe@#1\endcsname\@empty#2\else#3\fi}

%% --- identité de l'établissement
\pfe@defkey{republique}{République Tunisienne}
\pfe@defkey{ministere}{Ministère de l'Enseignement Supérieur\\et de la Recherche Scientifique}
\pfe@defkey{universite}{}
\pfe@defkey{etablissement}{}
\pfe@defkey{etablissement-court}{}
\pfe@defkey{departement}{}
\pfe@defkey{republique-ar}{الجمهورية التونسية}
\pfe@defkey{ministere-ar}{وزارة التعليم العالي والبحث العلمي}
\pfe@defkey{universite-ar}{}
\pfe@defkey{etablissement-ar}{}
\pfe@defkey{logo-universite}{}
\pfe@defkey{logo-etablissement}{}
\pfe@defkey{logo-organisme}{}
\pfe@defkey{logo-republique}{}
%% --- le diplôme
\pfe@defkey{type-document}{Rapport de Projet de Fin d'Études}
\pfe@defkey{mention-diplome}{présenté en vue de l'obtention du}
\pfe@defkey{diplome}{Diplôme National d'Ingénieur}
\pfe@defkey{domaine}{}
\pfe@defkey{specialite-label}{Spécialité}
\pfe@defkey{specialite}{}
\pfe@defkey{option}{}
\pfe@defkey{code}{}
%% --- le projet
\pfe@defkey{titre}{Titre du projet}
\pfe@defkey{sous-titre}{}
\pfe@defkey{titre-en}{}
\pfe@defkey{titre-ar}{}
\pfe@defkey{organisme}{}
\pfe@defkey{organisme-adresse}{}
\pfe@defkey{organisme-label}{Organisme d'accueil}
\pfe@defkey{realise-par-label}{Réalisé par}
\pfe@defkey{encadre-par-label}{Encadré par}
\pfe@defkey{date-soutenance}{}
\pfe@defkey{annee}{2025--2026}
\pfe@defkey{annee-label}{Année universitaire}
\pfe@defkey{lieu}{}
%% --- mise en page (profil)
\pfe@defkey{marge-haut}{2.5cm}
\pfe@defkey{marge-bas}{2.5cm}
\pfe@defkey{marge-gauche}{2.5cm}
\pfe@defkey{marge-droite}{2.5cm}
\pfe@defkey{reliure}{0cm}
\pfe@defkey{interligne}{1.5}
\pfe@defkey{espace-paragraphe}{6pt}
\pfe@defkey{alinea}{0pt}
\pfe@defkey{numero-page}{centre}          % centre | droite | gauche | xsurn | aucun
\pfe@defkey{entete}{chapitre}             % chapitre | titre | aucun | titre-auteurs
\pfe@defkey{pied-gauche}{}
\pfe@defkey{pied-droite}{}
\pfe@defkey{chapitre-style}{moderne}      % moderne | classique | sobre | encadre
\pfe@defkey{chapitre-numeros}{arabe}      % arabe | romain
\pfe@defkey{chapitre-nouvelle-page}{oui}
\pfe@defkey{intro-conclusion-toc}{non}    % les "Introduction/Conclusion" de chapitre dans la TDM ?
\pfe@defkey{legende-tableau}{dessus}      % dessus | dessous
\pfe@defkey{legende-style}{gras-italique} % gras-italique | italique | normal
\pfe@defkey{legende-sep}{deuxpoints}      % deuxpoints | tiret | point
\pfe@defkey{numerotation-objets}{chapitre}% chapitre | continue
\pfe@defkey{couleur}{1F3864}
\pfe@defkey{page-de-garde}{classique}     % classique | insat | enit | essai | esprit | sobre | humanites | iset | pdf
\pfe@defkey{page-de-garde-pdf}{}
\pfe@defkey{jury-sur-garde}{oui}
\pfe@defkey{cadre-garde}{non}
\pfe@defkey{dos-pdf}{}

\pgfkeys{/pfe/couleur/.code={\def\pfe@couleur{#1}\definecolor{pfeaccent}{HTML}{#1}}}
\pgfkeys{/pfe/.unknown/.code={\ClassWarning{tnpfe}{Clé inconnue : \pgfkeyscurrentname}}}

%% --- listes : auteurs, encadrants, jury
\def\pfe@auteurs{}\def\pfe@nbauteurs{0}
\newcounter{pfe@auteur}
\newcommand\pfeauteur[2][]{\stepcounter{pfe@auteur}%
  \listgadd\pfe@auteurs{#2}%
  \csgdef{pfe@auteur@naiss@\the\value{pfe@auteur}}{#1}}
\def\pfe@encacad{}\def\pfe@encpro{}
\newcommand\pfeencadrant[3][academique]{% [academique|professionnel]{Nom}{qualité}
  \ifstrequal{#1}{professionnel}{\listgadd\pfe@encpro{{#2}{#3}}}{\listgadd\pfe@encacad{{#2}{#3}}}}
\def\pfe@jury{}
\newcommand\pfejury[2]{\listgadd\pfe@jury{{#1}{#2}}}% {Rôle}{Nom}

%% ------------------------------------------------------------------ résumés (stockés, réutilisés devant et au dos)
\newcommand\pferesume[3]{% {fr|en|ar}{texte}{mots-clés}
  \long\csgdef{pfe@resume@#1}{#2}\csgdef{pfe@motscles@#1}{#3}}
\newcommand\pfe@resume@titre[1]{\ifstrequal{#1}{fr}{Résumé}{\ifstrequal{#1}{en}{Abstract}{ملخص}}}
\newcommand\pfe@motscles@titre[1]{\ifstrequal{#1}{fr}{Mots-clés}{\ifstrequal{#1}{en}{Keywords}{الكلمات المفاتيح}}}

%% ------------------------------------------------------------------ application du profil (fin du préambule)
\newlength\pfe@parskip
\AtEndPreamble{%
  \geometry{top=\pfe@marge@haut,bottom=\pfe@marge@bas,left=\pfe@marge@gauche,
    right=\pfe@marge@droite,bindingoffset=\pfe@reliure,headheight=15pt,footskip=1.2cm}%
  \setstretch{\pfe@interligne}%
  \setlength\emergencystretch{2.5em}% texte justifié français sans débordement
  \setlength\parskip{\pfe@espace@paragraphe}%
  \setlength\parindent{\pfe@alinea}%
  \pfe@appliquer@legendes
  \pfe@appliquer@chapitres
  \pfe@appliquer@numerotation
  \pfe@appliquer@entetes
  \if@pfe@brouillon\pfe@filigrane\fi
}
% les clés à tiret sont stockées avec le tiret : alias pratiques
\def\pfe@marge@haut{\csname pfe@marge-haut\endcsname}
\def\pfe@marge@bas{\csname pfe@marge-bas\endcsname}
\def\pfe@marge@gauche{\csname pfe@marge-gauche\endcsname}
\def\pfe@marge@droite{\csname pfe@marge-droite\endcsname}
\def\pfe@espace@paragraphe{\csname pfe@espace-paragraphe\endcsname}

%% ------------------------------------------------------------------ légendes
\DeclareCaptionLabelSeparator{frcolon}{\nobreakspace:\space}
\DeclareCaptionLabelSeparator{frdash}{\space--\space}
\newcommand\pfe@appliquer@legendes{%
  \edef\@tmpsep{\pfeval{legende-sep}}%
  \ifdefstring\@tmpsep{tiret}{\captionsetup{labelsep=frdash}}{%
    \ifdefstring\@tmpsep{point}{\captionsetup{labelsep=period}}{\captionsetup{labelsep=frcolon}}}%
  \edef\@tmpsty{\pfeval{legende-style}}%
  \ifdefstring\@tmpsty{italique}{\captionsetup{font={small,it},labelfont=it}}{%
    \ifdefstring\@tmpsty{normal}{\captionsetup{font=small}}{%
      \captionsetup{font=small,labelfont=bf,textfont=it}}}%
  \captionsetup{justification=centering,singlelinecheck=true,skip=6pt}%
  \edef\@tmppos{\pfeval{legende-tableau}}%
  \ifdefstring\@tmppos{dessous}{\captionsetup[table]{position=below}}{\captionsetup[table]{position=above}}%
  \captionsetup[figure]{position=below}%
  \addto\captionsfrench{\renewcommand\tablename{Tableau}\renewcommand\figurename{Figure}%
    \renewcommand\listfigurename{Liste des figures}\renewcommand\listtablename{Liste des tableaux}}%
  \renewcommand\listfigurename{\if@pfe@en List of figures\else Liste des figures\fi}%
  \renewcommand\listtablename{\if@pfe@en List of tables\else Liste des tableaux\fi}%
}

%% ------------------------------------------------------------------ numérotation
\newcommand\pfe@appliquer@numerotation{%
  \edef\@tmpnum{\pfeval{chapitre-numeros}}%
  \ifdefstring\@tmpnum{romain}{\renewcommand\thechapter{\Roman{chapter}}}{}%
  \edef\@tmpobj{\pfeval{numerotation-objets}}%
  \ifdefstring\@tmpobj{continue}{%
    \counterwithout{figure}{chapter}\counterwithout{table}{chapter}\counterwithout{equation}{chapter}}{%
    \counterwithin{figure}{chapter}\counterwithin{table}{chapter}\counterwithin{equation}{chapter}}%
  \setcounter{secnumdepth}{3}\setcounter{tocdepth}{2}%
}

%% ------------------------------------------------------------------ titres
\newcommand\pfe@chapname{\if@pfe@en Chapter\else Chapitre\fi}
\newcommand\pfe@appliquer@chapitres{%
  \edef\@tmpchap{\pfeval{chapitre-style}}%
  \ifdefstring\@tmpchap{classique}{%
    \titleformat{\chapter}[display]{\normalfont\bfseries\centering}
      {\fontsize{20}{24}\selectfont\pfe@chapname~\thechapter}{0.8em}{\fontsize{22}{27}\selectfont}%
  }{\ifdefstring\@tmpchap{sobre}{%
    \titleformat{\chapter}[hang]{\normalfont\bfseries\fontsize{20}{24}\selectfont}
      {\pfe@chapname~\thechapter\space:}{0.5em}{}%
  }{\ifdefstring\@tmpchap{encadre}{%
    \titleformat{\chapter}[display]{\normalfont\bfseries}
      {\begin{tikzpicture}\node[fill=pfeaccent,text=white,inner sep=8pt,font=\fontsize{20}{24}\selectfont\bfseries]
        {\pfe@chapname~\thechapter};\end{tikzpicture}}{1em}
      {\color{pfeaccent}\fontsize{24}{29}\selectfont}[\vspace{2pt}{\color{pfeaccent}\titlerule[1.2pt]}]%
  }{% moderne (défaut)
    \titleformat{\chapter}[display]{\normalfont\bfseries\color{pfeaccent}}
      {\fontsize{16}{19}\selectfont\scshape\pfe@chapname~\thechapter}{0.4em}
      {\fontsize{24}{29}\selectfont\raggedright\hyphenpenalty=10000}[{\vspace{4pt}\titlerule[1.2pt]}]%
  }}}%
  \titlespacing*{\chapter}{0pt}{0pt}{30pt}%
  \titleformat{\section}{\normalfont\bfseries\fontsize{16}{19}\selectfont\color{pfeaccent}\raggedright\hyphenpenalty=10000}{\thesection}{0.8em}{}%
  \titlespacing*{\section}{0pt}{12pt}{12pt}%
  \titleformat{\subsection}{\normalfont\bfseries\fontsize{14}{17}\selectfont}{\thesubsection}{0.8em}{}%
  \titlespacing*{\subsection}{0pt}{9pt}{6pt}%
  \titleformat{\subsubsection}{\normalfont\bfseries\fontsize{12}{15}\selectfont}{\thesubsubsection}{0.8em}{}%
  \titlespacing*{\subsubsection}{0pt}{6pt}{3pt}%
  \titleformat{\paragraph}[runin]{\normalfont\bfseries\itshape}{}{0pt}{}[\space:]%
  \edef\@tmpnp{\pfeval{chapitre-nouvelle-page}}%
  \ifdefstring\@tmpnp{non}{\titleclass{\chapter}{top}}{}%
}
%% jamais de titre en bas de page (exigence ISGIS / ISET Nabeul)
\pretocmd{\section}{\needspace{5\baselineskip}}{}{}
\pretocmd{\subsection}{\needspace{4\baselineskip}}{}{}

%% Introduction / conclusion de chapitre : non numérotées, hors TDM (sauf réglage)
\newcommand\pfe@sectionnonnumerotee[1]{%
  \section*{#1}%
  \edef\@tmpic{\pfeval{intro-conclusion-toc}}%
  \ifdefstring\@tmpic{oui}{\addcontentsline{toc}{section}{#1}}{}}
\newcommand\introchapitre{\pfe@sectionnonnumerotee{Introduction}}
\newcommand\conclusionchapitre{\pfe@sectionnonnumerotee{Conclusion}}

%% Introduction générale / conclusion générale : chapitres non numérotés, dans la TDM
\newcommand\pfe@chapitrenonnumerote[1]{%
  \chapter*{#1}\addcontentsline{toc}{chapter}{#1}\markboth{#1}{#1}}
\newcommand\introductiongenerale{\debutcorps\pfe@chapitrenonnumerote{\if@pfe@en General introduction\else Introduction générale\fi}}
\newcommand\conclusiongenerale{\pfe@chapitrenonnumerote{\if@pfe@en General conclusion\else Conclusion générale\fi}}
\newcommand\chapitrenonnumerote[1]{\pfe@chapitrenonnumerote{#1}}

%% ------------------------------------------------------------------ en-têtes / pieds de page
\newcommand\pfe@numero{%
  \edef\@tmpnp{\pfeval{numero-page}}%
  \ifdefstring\@tmpnp{xsurn}{\thepage/\pageref*{LastPage}}{\thepage}}
\newcommand\pfe@appliquer@entetes{%
  \fancypagestyle{pfe}{%
    \fancyhf{}%
    \edef\@tmpen{\pfeval{entete}}%
    \ifdefstring\@tmpen{chapitre}{\fancyhead[L]{\small\itshape\nouppercase{\leftmark}}%
      \fancyhead[R]{\small\itshape\pfeval{etablissement-court}}\renewcommand\headrulewidth{0.4pt}}{%
    \ifdefstring\@tmpen{titre}{\fancyhead[L]{\small\itshape\pfe@titrecourt}%
      \fancyhead[R]{\small\itshape\pfeval{etablissement-court}}\renewcommand\headrulewidth{0.4pt}}{%
    \ifdefstring\@tmpen{titre-auteurs}{\fancyhead[L]{\small\pfe@titrecourt\hspace{2em}\pfe@auteursenligne}%
      \renewcommand\headrulewidth{0.4pt}}{\renewcommand\headrulewidth{0pt}}}}%
    \fancyfoot[L]{\small\pfeval{pied-gauche}}%
    \edef\@tmpnp{\pfeval{numero-page}}%
    \ifdefstring\@tmpnp{droite}{\fancyfoot[R]{\pfe@numero}\fancyfoot[C]{}}{%
      \ifdefstring\@tmpnp{gauche}{\fancyfoot[L]{\pfe@numero}\fancyfoot[R]{\small\pfeval{pied-droite}}}{%
      \ifdefstring\@tmpnp{aucun}{}{\fancyfoot[C]{\pfe@numero}\fancyfoot[R]{\small\pfeval{pied-droite}}}}}%
  }%
  \fancypagestyle{plain}{\fancyhf{}\renewcommand\headrulewidth{0pt}%
    \edef\@tmpnp{\pfeval{numero-page}}%
    \ifdefstring\@tmpnp{droite}{\fancyfoot[R]{\pfe@numero}}{%
      \ifdefstring\@tmpnp{gauche}{\fancyfoot[L]{\pfe@numero}}{%
      \ifdefstring\@tmpnp{aucun}{}{\fancyfoot[C]{\pfe@numero}}}}}%
  \pagestyle{pfe}%
  \renewcommand\chaptermark[1]{\markboth{\ifnum\c@secnumdepth>\m@ne\pfe@chapname~\thechapter.\ \fi##1}{}}%
}
\pfe@defkey{titre-court}{}
\newcommand\pfe@titrecourt{\pfeifempty{titre-court}{\pfeval{titre}}{\pfeval{titre-court}}}
\newcommand\pfe@auteursenligne{\def\@sep{}\renewcommand*\do[1]{\@sep##1\def\@sep{, }}\dolistloop\pfe@auteurs}

%% ------------------------------------------------------------------ zones du document
\newcommand\debutpreliminaires{\clearpage\pagenumbering{roman}\setcounter{page}{1}\pagestyle{plain}}
\newif\if@pfe@corps
\newcommand\debutcorps{\if@pfe@corps\else\clearpage\pagenumbering{arabic}\setcounter{page}{1}%
  \pagestyle{pfe}\global\@pfe@corpstrue\fi}
\newcommand\pfetocannexes{\renewcommand\pfe@chapname{\if@pfe@en Appendix\else Annexe\fi}}
\newcommand\debutannexes{%
  \clearpage\appendix
  \renewcommand\thechapter{\Alph{chapter}}%
  \pfe@chapitrenonnumerote{\if@pfe@en Appendices\else Annexes\fi}%
  \pfetocannexes\addtocontents{toc}{\protect\pfetocannexes}%
  \titleformat{\chapter}[hang]{\normalfont\bfseries\fontsize{18}{22}\selectfont\color{pfeaccent}}
    {\pfe@chapname~\thechapter\space:}{0.5em}{}%
  \titlespacing*{\chapter}{0pt}{0pt}{18pt}}

%% ------------------------------------------------------------------ pages préliminaires
\newenvironment{dedicaces}[1][\if@pfe@en Dedication\else Dédicaces\fi]{%
  \clearpage\thispagestyle{plain}%
  \chapter*{#1}\addcontentsline{toc}{chapter}{#1}%
  \itshape\raggedleft\setstretch{1.5}}{\par\clearpage}
\newenvironment{dedicace}[1][]{\par\vspace*{1.5em}\begin{minipage}{0.8\linewidth}\raggedleft\itshape
  \ifstrempty{#1}{}{{\upshape\bfseries #1}\par\medskip}}{\par\end{minipage}\par\vspace{1em}}
\newenvironment{remerciements}[1][\if@pfe@en Acknowledgements\else Remerciements\fi]{%
  \chapter*{#1}\addcontentsline{toc}{chapter}{#1}\justifying}{\clearpage}

%% Page de résumés (devant) : fr + en (+ ar si fourni)
\newcommand\pfe@unresume[1]{%
  \ifcsdef{pfe@resume@#1}{%
    \ifstrequal{#1}{ar}{%
      \begin{otherlanguage}{arabic}%
      \section*{\pfe@resume@titre{ar}}\csuse{pfe@resume@ar}\par\smallskip
      \textbf{\pfe@motscles@titre{ar}} : \csuse{pfe@motscles@ar}%
      \end{otherlanguage}}{%
      \ifstrequal{#1}{en}{\begin{otherlanguage}{english}}{\begin{otherlanguage}{french}}%
      \section*{\pfe@resume@titre{#1}}\justifying\csuse{pfe@resume@#1}\par\smallskip
      \noindent\textbf{\pfe@motscles@titre{#1}}\ifstrequal{#1}{fr}{\nobreakspace}{}: \csuse{pfe@motscles@#1}%
      \end{otherlanguage}}\par\bigskip}{}}
\newcommand\pageresumes[1][fr,en,ar]{%
  \chapter*{\if@pfe@en Abstract\else Résumé\fi}\addcontentsline{toc}{chapter}{\if@pfe@en Abstract\else Résumé\fi}%
  \forcsvlist\pfe@unresume{#1}\clearpage}

%% Tables & listes
\newcommand\tables{%
  \tableofcontents\clearpage
  \iftotalfigures\listoffigures\clearpage\fi
  \iftotaltables\listoftables\clearpage\fi}
\RequirePackage[figure,table]{totalcount}
\titlecontents{chapter}[0pt]{\addvspace{8pt}\bfseries}{\pfe@chapname~\thecontentslabel\ :\ }{}{\titlerule*[0.6pc]{.}\contentspage}
\titlecontents{section}[1.5em]{}{\contentslabel{2.3em}}{}{\titlerule*[0.6pc]{.}\contentspage}
\titlecontents{subsection}[3.8em]{\small}{\contentslabel{3.2em}}{}{\titlerule*[0.6pc]{.}\contentspage}

%% ------------------------------------------------------------------ outils d'écriture technique
%% siunitx à la française : virgule décimale, unités tunisiennes courantes
\RequirePackage{siunitx}
\sisetup{locale=FR,output-decimal-marker={,},group-separator={\,},group-minimum-digits=4,
  per-mode=symbol,inter-unit-product=\ensuremath{{}\cdot{}}}
\DeclareSIUnit\dinar{DT}
\DeclareSIUnit\decanewton{daN}
\DeclareSIUnit\wattcrete{Wc}
\DeclareSIUnit\kilowattcrete{kWc}
\DeclareSIUnit\tep{tep}
\DeclareSIUnit\trmin{tr/min}
\DeclareSIUnit\bar{bar}
\DeclareSIUnit\voltampere{VA}
\DeclareSIUnit\dBm{dBm}
\DeclareSIUnit\dBi{dBi}
\DeclareSIUnit\dB{dB}

%% "avec :" — définition des symboles après une formule
\newenvironment{avec}{\par\noindent avec\nobreakspace:\begin{itemize}[nosep,leftmargin=2.2em,label=--]}{\end{itemize}}
\newcommand\symb[3]{\item $#1$\nobreakspace: #2\ifstrempty{#3}{}{ (en #3)}\,;}
%% Application numérique, résultat encadré, vérification
\newcommand\AN[1]{\par\noindent\textit{A.N.}\nobreakspace: $#1$\par}
\newcommand\resultat[1]{\par\smallskip\centerline{\fbox{$\displaystyle #1$}}\par\smallskip}
\newcommand\verif[2]{\par\noindent$#1$ \quad$\Rightarrow$\quad \textbf{#2}\par}
%% Encadrés
\RequirePackage[most]{tcolorbox}
\newtcolorbox{remarque}{colback=pfeaccent!5,colframe=pfeaccent!60,boxrule=0.5pt,arc=2pt,
  left=6pt,right=6pt,top=4pt,bottom=4pt,fontupper=\small,title={Remarque},fonttitle=\bfseries\small,
  coltitle=white,colbacktitle=pfeaccent!80}

%% Code source (annexes surtout)
\lstset{basicstyle=\ttfamily\footnotesize,breaklines=true,frame=single,rulecolor=\color{black!30},
  numbers=left,numberstyle=\tiny\color{black!50},showstringspaces=false,tabsize=2,
  keywordstyle=\bfseries\color{pfeaccent},commentstyle=\itshape\color{black!55},
  stringstyle=\color{red!50!black},captionpos=t,extendedchars=true,inputencoding=utf8,
  literate={é}{{\'e}}1{è}{{\`e}}1{à}{{\`a}}1{ç}{{\c c}}1{ê}{{\^e}}1{ù}{{\`u}}1{ô}{{\^o}}1{î}{{\^i}}1}
\renewcommand\lstlistingname{Code}
\renewcommand\lstlistlistingname{Liste des codes}

%% ------------------------------------------------------------------ figures à fournir (placeholders suivis)
%% \figureafournir[hauteur]{Ce que l'image doit montrer}{Légende}{label}
%% → un cadre hachuré, la légende définitive, une entrée dans le journal « figures-a-fournir »
%%   (fichier <main>.afournir, lu par `pfe.py manquants`) et un avertissement à la compilation.
\newwrite\pfe@afournir
\AtBeginDocument{\immediate\openout\pfe@afournir=\jobname.afournir}
\newcounter{pfe@nbafournir}
\newcommand\figureafournir[4][6cm]{%
  \stepcounter{pfe@nbafournir}%
  \begin{figure}[H]\centering
    \begin{tikzpicture}
      \node[draw=pfeaccent!60,dashed,line width=0.8pt,fill=pfeaccent!4,minimum width=0.92\linewidth,
        minimum height=#1,align=center,text width=0.8\linewidth,font=\small\sffamily\color{pfeaccent!80!black}]
        {\textbf{IMAGE À FOURNIR}\\[4pt]#2\\[4pt]{\footnotesize\color{black!50}(remplacer par \texttt{\textbackslash includegraphics} — label : \texttt{#4})}};
    \end{tikzpicture}
    \caption{#3}\label{#4}
  \end{figure}%
  \immediate\write\pfe@afournir{#4 | p.\thepage | \detokenize{#2}}%
  \ClassWarningNoLine{tnpfe}{Figure à fournir : #4}}
\AtEndDocument{\ifnum\value{pfe@nbafournir}>0
  \ClassWarningNoLine{tnpfe}{\the\value{pfe@nbafournir} figure(s) encore à fournir (voir \jobname.afournir)}\fi}
%% \afaire{texte} : note visible (rouge) pour une information manquante, comptée par `pfe.py manquants`
\newcommand\afaire[1]{{\color{red!70!black}\sffamily\small[À COMPLÉTER : #1]}%
  \immediate\write\pfe@afournir{AFAIRE | p.\thepage | \detokenize{#1}}}

%% Filigrane brouillon
\newcommand\pfe@filigrane{%
  \AddToHook{shipout/background}{\put(0,0){\begin{tikzpicture}[remember picture,overlay]
    \node[rotate=45,scale=7,text opacity=0.06] at (current page.center) {BROUILLON};\end{tikzpicture}}}}

%% ------------------------------------------------------------------ bibliographie
%% \pfebiblio[biber|bibtex]{numerique|auteur-annee|apa|alphabetique}
%%   numerique     : [1] dans l'ordre d'apparition (IEEE ; ingénieurs, famille A des guides)
%%   alphabetique  : [1] trié par auteur (ISET Zaghouan, FST, EPI)
%%   auteur-annee  : (Auteur, 2020) — ESSTS, ESSAI, Harvard (ISG)
%%   apa           : APA 7 (ISEAHZ, Université de Tunis gestion) — nécessite biber
\newcommand\pfebiblio[2][bibtex]{%
  \ifstrequal{#2}{apa}{\RequirePackage[backend=biber,style=apa]{biblatex}}{%
  \ifstrequal{#2}{auteur-annee}{\RequirePackage[backend=#1,style=authoryear,maxcitenames=2,
      uniquelist=false,dashed=false]{biblatex}}{%
  \ifstrequal{#2}{alphabetique}{\RequirePackage[backend=#1,style=numeric-comp,sorting=nyt,
      maxbibnames=6]{biblatex}}{%
    \RequirePackage[backend=#1,style=numeric-comp,sorting=none,maxbibnames=6]{biblatex}}}}%
  \DefineBibliographyStrings{french}{urlseen={consulté le},bibliography={Bibliographie}}%
  \DefineBibliographyStrings{english}{urlseen={accessed on}}%
  \urlstyle{same}\BiblatexSplitbibDefernumbersWarningOff}
\newcommand\bibliographieetnetographie[1][\if@pfe@en Webography\else Netographie\fi]{%
  \printbibliography[nottype=online,heading=bibintoc,title={\if@pfe@en Bibliography\else Bibliographie\fi}]%
  \printbibliography[type=online,heading=bibintoc,title={#1}]}

%% ------------------------------------------------------------------ chargements finaux
\RequirePackage{tnpfe-garde}
\RequirePackage{tnpfe-tableaux}
\RequirePackage{tnpfe-diagrammes}
\RequirePackage{xurl}% coupure des URL longues (bibliographie, netographie)
\RequirePackage[hidelinks,unicode,bookmarksnumbered,pdfencoding=auto]{hyperref}
\RequirePackage[nameinlink,noabbrev]{cleveref}
\RequirePackage[acronym,nonumberlist,nopostdot,nogroupskip,toc]{glossaries}
\makenoidxglossaries
\newglossary[slg]{symboles}{sym}{sbl}{\if@pfe@en Nomenclature\else Liste des symboles\fi}
\setacronymstyle{long-short}
\renewcommand*{\acronymname}{\if@pfe@en List of abbreviations\else Liste des abréviations\fi}
%% \sigle{API}{Automate Programmable Industriel}  /  \symbole{fc28}{$f_{c28}$}{Résistance ...}{MPa}
\newcommand\sigle[2]{\newacronym{#1}{#1}{#2}}
\newcommand\symbole[4]{\newglossaryentry{sym-#1}{type=symboles,name={#2},description={#3},symbol={#4},sort={#1}}}
\newcommand\listeabreviations{\printnoidxglossary[type=\acronymtype,style=long,title={\if@pfe@en List of abbreviations\else Liste des abréviations\fi}]\clearpage}
\newglossarystyle{pfesymboles}{%
  \setglossarystyle{long3col}%
  \renewenvironment{theglossary}{\begin{longtable}{@{}p{0.16\linewidth}p{0.62\linewidth}p{0.16\linewidth}@{}}
    \toprule\textbf{Symbole}&\textbf{Désignation}&\textbf{Unité}\\\midrule\endhead}{\bottomrule\end{longtable}}%
  \renewcommand*{\glossentry}[2]{\glsentryitem{##1}\glstarget{##1}{\glossentryname{##1}}&\glossentrydesc{##1}&\glossentrysymbol{##1}\\}}
\newcommand\listesymboles{\printnoidxglossary[type=symboles,style=pfesymboles,sort=def]\clearpage}
\crefname{figure}{figure}{figures}\Crefname{figure}{Figure}{Figures}
\crefname{table}{tableau}{tableaux}\Crefname{table}{Tableau}{Tableaux}
\crefname{equation}{équation}{équations}\Crefname{equation}{Équation}{Équations}
\crefname{chapter}{chapitre}{chapitres}\Crefname{chapter}{Chapitre}{Chapitres}
\crefname{section}{section}{sections}\Crefname{section}{Section}{Sections}
\crefname{appendix}{annexe}{annexes}\Crefname{appendix}{Annexe}{Annexes}
\crefname{lstlisting}{code}{codes}\Crefname{lstlisting}{Code}{Codes}
\creflabelformat{equation}{(#2#1#3)}

\endinput
