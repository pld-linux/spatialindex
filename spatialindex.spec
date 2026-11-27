#
# Conditional build:
%bcond_without	tests	# build without tests

Summary:	Spatial Index Library
Summary(pl.UTF-8):	Biblioteka Spatial Index
Name:		spatialindex
Version:	2.1.0
Release:	1
License:	MIT
Group:		Libraries
Source0:	https://github.com/libspatialindex/libspatialindex/releases/download/%{version}/%{name}-src-%{version}.tar.bz2
# Source0-md5:	f2514875cf5fdcbc91f37b6a09342e83
Patch0:		%{name}-cmake-export.patch
URL:		https://libspatialindex.github.io/
BuildRequires:	cmake >= 3.13
BuildRequires:	libstdc++-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This package provides a general framework for developing spatial
indices. Currently it defines generic interfaces, provides simple main
memory and disk based storage managers and a robust implementation of
an R*-tree, an MVR-tree and a TPR-tree.

%description -l pl.UTF-8
Ten pakiet zawiera ogólny szkielet do tworzenia indeksów
przestrzennych. Aktualnie definiuje ogólne interfejsy, udostępnia
proste zarządzanie główną pamięcią i przechowywaniem danych na dysku
oraz silną implementację drzew R*, MVR i TPR.

%package devel
Summary:	Header files for Spatial Index Library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki Spatial Index
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description devel
Header files for Spatial Index Library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki Spatial Index.

%package static
Summary:	Static version of Spatial Index Library
Summary(pl.UTF-8):	Statyczna wersja biblioteki Spatial Index
Group:		Development/Libraries
Requires:	%{name}-devel = %{version}-%{release}

%description static
Static version of Spatial Index Library.

%description static -l pl.UTF-8
Statyczna wersja biblioteki Spatial Index.

%prep
%setup -q -n %{name}-src-%{version}
%patch -P0 -p1

%build
%cmake -B build-static \
	-DBUILD_SHARED_LIBS=OFF \
	-DBUILD_TESTING=OFF

%{__make} -C build-static

%cmake -B build \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_TESTING=%{?with_tests:ON}%{!?with_tests:OFF}

%{__make} -C build

%if %{with tests}
%{__make} -C build test
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build-static install \
	DESTDIR=$RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS
%{_libdir}/libspatialindex.so.*.*.*
%ghost %{_libdir}/libspatialindex.so.8
%{_libdir}/libspatialindex_c.so.*.*.*
%ghost %{_libdir}/libspatialindex_c.so.8

%files devel
%defattr(644,root,root,755)
%{_libdir}/libspatialindex.so
%{_libdir}/libspatialindex_c.so
%{_includedir}/spatialindex
%{_pkgconfigdir}/libspatialindex.pc
%{_libdir}/cmake/libspatialindex

%files static
%defattr(644,root,root,755)
%{_libdir}/libspatialindex.a
%{_libdir}/libspatialindex_c.a
