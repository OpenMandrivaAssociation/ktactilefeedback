%define major 1
%define libname %mklibname ktactilefeedback
%define devname %mklibname ktactilefeedback -d

Name:		ktactilefeedback
Version:	0.0.0~20250920
Release:	3
Source0:	https://invent.kde.org/jbbgameich/ktactilefeedback/-/archive/master/ktactilefeedback-master.tar.bz2#/ktactilefeedback-%{version}.tar.bz2
Summary:	Library for haptic feedback on mobile devices
URL:		https://invent.kde.org/jbbgameich/ktactilefeedback
License:	GPL
Group:		System/Libraries
BuildSystem:	cmake
BuildOption:	-DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON
BuildRequires:	cmake(ECM)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Multimedia)
BuildRequires:	cmake(Qt6Qml)
BuildRequires:	cmake(Qt6Test)

%description
Library for haptic feedback on mobile devices

%package -n %{libname}
Summary:	Library for haptic feedback on mobile devices
Group:		System/Libraries

%description -n %{libname}
Library for haptic feedback on mobile devices

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}

%description -n %{devname}
Development files (Headers etc.) for %{name}.

%files -n %{libname}
%{_libdir}/*.so.%{major}*
%{_qtdir}/plugins/feedback
%{_qtdir}/qml/org/kde/tactilefeedback

%files -n %{devname}
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/cmake/*
