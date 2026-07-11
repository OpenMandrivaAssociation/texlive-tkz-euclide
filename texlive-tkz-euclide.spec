%global tl_name tkz-euclide
%global tl_revision 77515

Name:		texlive-%{tl_name}
Epoch:		1
Version:	5.13c
Release:	%{tl_revision}.1
Summary:	Tools for drawing Euclidean geometry
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/tkz/tkz-euclide
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tkz-euclide.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tkz-euclide.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The tkz-euclide package is a set of files designed to give math teachers
and students easy access to the programming of Euclidean geometry with
TikZ.

