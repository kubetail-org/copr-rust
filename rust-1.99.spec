Name:           rust-1.99
Version:        1.99.1
Release:        1%{?dist}
Summary:        The Rust Programming Language (1.99 series)

%global rustroot  /usr/lib/rust-1.99
%global rusttriple %{_target_cpu}-unknown-linux-gnu
%global debug_package %{nil}
%global __strip /bin/true
AutoProv:       no
# rustc's own libraries ship in the package, under a path no other package uses.
%global __requires_exclude ^(librustc_driver-|libLLVM\\.so\\..*-rust-)

License:        (Apache-2.0 OR MIT) AND Unicode-3.0 AND BSD-3-Clause AND ISC AND Zlib
URL:            https://www.rust-lang.org
# A rustc build needs the previous release as its bootstrap compiler, which no
# distro chroot has, so this repackages the upstream release binaries.
Source0:        https://static.rust-lang.org/dist/rustc-%{version}-x86_64-unknown-linux-gnu.tar.xz
Source1:        https://static.rust-lang.org/dist/cargo-%{version}-x86_64-unknown-linux-gnu.tar.xz
Source2:        https://static.rust-lang.org/dist/rust-std-%{version}-x86_64-unknown-linux-gnu.tar.xz
Source10:       https://static.rust-lang.org/dist/rustc-%{version}-aarch64-unknown-linux-gnu.tar.xz
Source11:       https://static.rust-lang.org/dist/cargo-%{version}-aarch64-unknown-linux-gnu.tar.xz
Source12:       https://static.rust-lang.org/dist/rust-std-%{version}-aarch64-unknown-linux-gnu.tar.xz

ExclusiveArch:  x86_64 aarch64

# rustc links through the system C compiler.
Requires:       gcc
Requires:       glibc-devel

Provides:       rust-1.99 = %{version}
Provides:       rust = %{version}
Provides:       cargo = %{version}

%description
Rust is a language for reliable and efficient software. This package provides
the 1.99 series of rustc, cargo and the standard library for the host.

%prep
%setup -q -c -T
%ifarch x86_64
for src in %{SOURCE0} %{SOURCE1} %{SOURCE2}; do tar -xJf "$src"; done
%endif
%ifarch aarch64
for src in %{SOURCE10} %{SOURCE11} %{SOURCE12}; do tar -xJf "$src"; done
%endif

%build

%install
for component in rustc cargo rust-std; do
  ./$component-%{version}-%{rusttriple}/install.sh \
    --destdir=%{buildroot} --prefix=%{rustroot} --disable-ldconfig
done
# install.sh's uninstall bookkeeping is useless under rpm.
rm -f %{buildroot}%{rustroot}/lib/rustlib/{install.log,uninstall.sh,manifest-*}

mkdir -p %{buildroot}%{_bindir}
for tool in rustc rustdoc cargo; do
  ln -s %{rustroot}/bin/$tool %{buildroot}%{_bindir}/$tool
  ln -s %{rustroot}/bin/$tool %{buildroot}%{_bindir}/$tool-1.99
done

%files
%license rustc-%{version}-%{rusttriple}/LICENSE-APACHE
%license rustc-%{version}-%{rusttriple}/LICENSE-MIT
%license rustc-%{version}-%{rusttriple}/COPYRIGHT
%doc rustc-%{version}-%{rusttriple}/README.md
%{_bindir}/rustc
%{_bindir}/rustdoc
%{_bindir}/cargo
%{_bindir}/rustc-1.99
%{_bindir}/rustdoc-1.99
%{_bindir}/cargo-1.99
%{rustroot}/

%changelog
* Fri Dec 11 2026 Andres <andres@kubetail.com> - 1.99.1-1
- Initial package
