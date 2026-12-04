#
# Conditional build:
%bcond_without	apidocs		# API documentation
%bcond_without	static_libs	# static libraries
#
Summary:	Ibis IRCv3 parsing library
Summary(pl.UTF-8):	Biblioteka Ibis do analizy protokołu IRCv3
Name:		ibis
Version:	0.20.0
Release:	1
License:	GPL v2+
Group:		Libraries
Source0:	https://downloads.sourceforge.net/pidgin/%{name}-%{version}.tar.xz
# Source0-md5:	c9f0072d19f6790beaf46b02f459cb05
URL:		https://keep.imfreedom.org/ibis/ibis/
BuildRequires:	birb-devel >= 0.11.0
# C17
BuildRequires:	gcc >= 6:7
%{?with_apidocs:BuildRequires:	gi-docgen >= 2025.3}
BuildRequires:	glib2-devel >= 1:2.80.0
BuildRequires:	hasl-devel >= 0.6.0
BuildRequires:	meson >= 1.1.0
BuildRequires:	ninja >= 1.5
BuildRequires:	pango-devel >= 1:1.54.0
BuildRequires:	pkgconfig
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
Requires:	birb%{?_isa} >= 0.11.0
Requires:	glib2%{?_isa} >= 1:2.80.0
Requires:	hasl%{?_isa} >= 0.6.0
Requires:	pango%{?_isa} >= 1:1.54.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A GObject based IRCv3 library.

%description -l pl.UTF-8
Oparta na bibliotece GObject biblioteka do protokołu IRCv3.

%package devel
Summary:	Header files for ibis library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki ibis
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	birb-devel%{?_isa} >= 0.11.0
Requires:	glib2-devel%{?_isa} >= 1:2.80.0
Requires:	hasl-devel%{?_isa} >= 0.6.0
Requires:	pango-devel%{?_isa} >= 1:1.54.0

%description devel
Header files for ibis library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki ibis.

%package static
Summary:	Static ibis library
Summary(pl.UTF-8):	Statyczna biblioteka ibis
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static ibis library.

%description static -l pl.UTF-8
Statyczna biblioteka ibis.

%package apidocs
Summary:	API documentation for ibis library
Summary(pl.UTF-8):	Dokumentacja API biblioteki ibis
Group:		Documentation
BuildArch:	noarch

%description apidocs
API documentation for ibis library.

%description apidocs -l pl.UTF-8
Dokumentacja API biblioteki ibis.

%prep
%setup -q

%build
%meson \
	%{!?with_static_libs:--default-library=shared} \
	%{!?with_apidocs:-Ddocs=false}

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

install -d $RPM_BUILD_ROOT%{_gidocdir}
%{__mv} $RPM_BUILD_ROOT%{_docdir}/ibis $RPM_BUILD_ROOT%{_gidocdir}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README.md
%{_libdir}/libibis.so.*.*.*
%ghost %{_libdir}/libibis.so.0
%{_libdir}/girepository-1.0/Ibis-1.0.typelib

%files devel
%defattr(644,root,root,755)
%{_libdir}/libibis.so
%{_includedir}/ibis-1.0
%{_datadir}/gir-1.0/Ibis-1.0.gir
%{_pkgconfigdir}/ibis.pc

%if %{with static_libs}
%files static
%defattr(644,root,root,755)
%{_libdir}/libibis.a
%endif

%if %{with apidocs}
%files apidocs
%defattr(644,root,root,755)
%{_gidocdir}/ibis
%endif
