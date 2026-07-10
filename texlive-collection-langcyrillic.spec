%global tl_name collection-langcyrillic
%global tl_revision 78950

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	Cyrillic
Group:		Publishing
URL:		https://www.ctan.org/pkg/collection-langcyrillic
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/collection-langcyrillic.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(babel-belarusian)
Requires:	texlive(babel-bulgarian)
Requires:	texlive(babel-kazakh)
Requires:	texlive(babel-russian)
Requires:	texlive(babel-serbian)
Requires:	texlive(babel-serbianc)
Requires:	texlive(babel-ukrainian)
Requires:	texlive(churchslavonic)
Requires:	texlive(cmcyr)
Requires:	texlive(collection-basic)
Requires:	texlive(collection-latex)
Requires:	texlive(cyrillic)
Requires:	texlive(cyrillic-bin)
Requires:	texlive(cyrplain)
Requires:	texlive(disser)
Requires:	texlive(eskd)
Requires:	texlive(eskdx)
Requires:	texlive(gost)
Requires:	texlive(hyphen-belarusian)
Requires:	texlive(hyphen-bulgarian)
Requires:	texlive(hyphen-churchslavonic)
Requires:	texlive(hyphen-kazakh)
Requires:	texlive(hyphen-mongolian)
Requires:	texlive(hyphen-russian)
Requires:	texlive(hyphen-serbian)
Requires:	texlive(hyphen-ukrainian)
Requires:	texlive(lcyw)
Requires:	texlive(lh)
Requires:	texlive(lhcyr)
Requires:	texlive(lshort-bulgarian)
Requires:	texlive(lshort-mongol)
Requires:	texlive(lshort-russian)
Requires:	texlive(lshort-ukr)
Requires:	texlive(mnhyphn)
Requires:	texlive(mongolian-babel)
Requires:	texlive(montex)
Requires:	texlive(mpman-ru)
Requires:	texlive(numnameru)
Requires:	texlive(pst-eucl-translation-bg)
Requires:	texlive(ruhyphen)
Requires:	texlive(russ)
Requires:	texlive(serbian-apostrophe)
Requires:	texlive(serbian-date-lat)
Requires:	texlive(serbian-def-cyr)
Requires:	texlive(serbian-lig)
Requires:	texlive(t2)
Requires:	texlive(texlive-ru)
Requires:	texlive(texlive-sr)
Requires:	texlive(ukrhyph)
Requires:	texlive(xecyrmongolian)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Support for Cyrillic scripts (Bulgarian, Russian, Serbian, Ukrainian),
even if Latin alphabets may also be used.

