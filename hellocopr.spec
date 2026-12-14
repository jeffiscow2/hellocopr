Name:           hellocopr
Version:        1.0.0
Release:        1%{?dist}
Summary:        A trivial program to show packaging with tito and Copr

License:        MIT
URL:            https://github.com/<github_username>/hellocopr
# Sources can be obtained by
# git clone https://github.com/<github_username>/hellocopr
# cd hellocopr
# tito build --tgz
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel

%description
Hellocopr is a demo program that prints a greeting and its version.
It shows how to package software with tito and build it in Copr.

%prep
%autosetup

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -L hellocopr

%files -f %{pyproject_files}
%{_bindir}/hellocopr

%changelog* Sun Dec 13 2026 jeffiscow <jeffiscow@jeffiscow.xyz>
- new package built with tito

