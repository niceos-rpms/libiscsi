%global         libiscsi_includedir  %{_includedir}/iscsi
%global         libiscsi_libdir      %{_libdir}/iscsi

Name:           libiscsi
Version:        1.20.3
Release:        1%{?dist}
Summary:        Library for accessing iSCSI devices
Summary(ru):    Библиотека для доступа к iSCSI-устройствам

License:        LGPL-2.1-or-later
URL:            https://github.com/sahlberg/libiscsi
Source0:        https://github.com/sahlberg/libiscsi/archive/%{version}.tar.gz#/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gnutls-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  popt-devel

# RU: Тесты не запускаем на билдерах: требуют окружение/сеть.
# EN: Tests are not run on builders: they require environment/network access.

%description
libiscsi provides a user-space API to connect to iSCSI targets and perform I/O.
It supports asynchronous operations and can be used to build applications for
network storage access without relying on a kernel iSCSI initiator.

%description -l ru
libiscsi предоставляет пользовательский API для подключения к iSCSI-целям и
выполнения операций с ними. Поддерживает асинхронные операции и подходит для
создания приложений, работающих с сетевыми хранилищами без использования
инициатора iSCSI в ядре.

%package        utils
Summary:        Utilities for libiscsi
Summary(ru):    Утилиты для libiscsi
License:        GPL-2.0-or-later
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-utils
Command line utilities for diagnostics and basic management of iSCSI sessions
using libiscsi.

%description -l ru -n %{name}-utils
Утилиты командной строки для диагностики и базового управления iSCSI-соединениями
с использованием libiscsi.

%package        devel
Summary:        Development files for libiscsi
Summary(ru):    Файлы разработки для libiscsi
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Header files and pkg-config metadata for developing applications that use
libiscsi.

%description -l ru -n %{name}-devel
Заголовочные файлы и pkg-config для разработки приложений, использующих libiscsi.

%prep
%autosetup -n %{name}-%{version} -p1
%autopatch -p1

%build
sh autogen.sh
%configure \
    --libdir=%{libiscsi_libdir} \
    --disable-werror \
    --without-libgcrypt \
    --with-gnutls
%make_build

%install
%make_install pkgconfigdir=%{_libdir}/pkgconfig

%{__install} -d -m 0755 %{buildroot}%{_sysconfdir}/ld.so.conf.d
echo %{libiscsi_libdir} > %{buildroot}%{_sysconfdir}/ld.so.conf.d/%{name}-%{_arch}.conf

rm -f %{buildroot}%{libiscsi_libdir}/libiscsi.a
rm -f %{buildroot}%{libiscsi_libdir}/libiscsi.la

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} %{buildroot}/*

%check
# RU: Сетевые/интеграционные тесты на билдерах отключены.
# EN: Network/integration tests are disabled on builders.

%ldconfig_scriptlets

%files
%license COPYING LICENCE-LGPL-2.1.txt
%doc README.md TODO
%dir %{libiscsi_libdir}
%{libiscsi_libdir}/libiscsi.so.11*
%config(noreplace) %{_sysconfdir}/ld.so.conf.d/%{name}-%{_arch}.conf

%files -n %{name}-utils
%license LICENCE-GPL-2.txt
%{_bindir}/iscsi-*
%{_mandir}/man1/iscsi-*.1*

%files -n %{name}-devel
%dir %{libiscsi_includedir}
%{libiscsi_includedir}/iscsi.h
%{libiscsi_includedir}/scsi-lowlevel.h
%{libiscsi_libdir}/libiscsi.so
%{_libdir}/pkgconfig/libiscsi.pc

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.20.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
