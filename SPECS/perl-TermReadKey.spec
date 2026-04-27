Name:           perl-TermReadKey
Version:        2.38
Release:        1%{?dist}
Summary:        A Perl module for simple terminal control
Summary(ru):    Perl-модуль для простого управления терминалом
License:        TermReadKey AND (GPL-1.0-or-later OR Artistic-1.0-Perl)
URL:            https://metacpan.org/release/TermReadKey
Source0:        https://cpan.metacpan.org/authors/id/J/JS/JSTOWE/TermReadKey-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/perl-TermReadKey/raw/rawhide/f/perl-TermReadKey-configure-c99.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

# RU: Для тестов.
# EN: For tests.
BuildRequires:  perl(Test::More)

%{?perl_default_filter}

%description
Term::ReadKey is a compiled Perl module that provides simple control over
terminal driver modes (cbreak/raw/cooked), supports non-blocking reads when
available, and includes helper routines for working with terminals.

%description -l ru
Term::ReadKey — компилируемый Perl-модуль для простого управления режимами
терминала (cbreak/raw/cooked), с поддержкой неблокирующего чтения (если
доступно) и набором полезных функций для работы с терминалом.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl-Test-Harness

%description -n %{name}-tests
Tests from %{name}. Execute them with "%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Тесты из %{name}. Запускайте их командой "%{_libexecdir}/%{name}/test".

%prep
%autosetup -p1 -n TermReadKey-%{version}

# RU: Помогаем генераторам распознать Perl-скрипты в тестах.
# EN: Help generators recognize Perl scripts in tests.
for F in t/*.t; do
    %{__perl} -i -MConfig -ple 'print $Config{startperl} if $. == 1 && !s{\A#!.*perl\b}{$Config{startperl}}' "$F"
    chmod +x "$F"
done

%build
CFLAGS="%{optflags}" \
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build OPTIMIZE="%{optflags}"

%install
%make_install

find %{buildroot} -type f -name perllocal.pod -delete
%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

# RU: Устанавливаем тесты.
# EN: Install tests.
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}/

cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/sh
cd %{_libexecdir}/%{name} && exec prove -I . -j "$(getconf _NPROCESSORS_ONLN)"
EOF
chmod 0755 %{buildroot}%{_libexecdir}/%{name}/test

%{_fixperms} -c %{buildroot}

%check
%make_build test

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.files
%doc Changes example README

%files tests
%{_libexecdir}/%{name}

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 2.38-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
