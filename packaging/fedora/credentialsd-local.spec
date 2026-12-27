Name:           credentialsd-local
Version:        0.4.0
Release:        1%{?dist}
Summary:        Local credentialsd daemon with Bluetooth and UV compatibility fixes
License:        LGPL-3.0-only AND GPL-3.0-only
URL:            https://github.com/joseburgosguntin/credentialsd
Source0:        credentialsd-local-%{version}.tar.gz
Source1:        credentialsd-cargo-vendor-%{version}.tar.gz

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  gcc
BuildRequires:  clang-devel
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libnfc)
BuildRequires:  pkgconfig(libpcsclite)
BuildRequires:  pkgconfig(openssl)
Requires:       credentialsd

%description
A locally built credentialsd daemon with Bluetooth adapter discovery and
protected-credential authentication fixes. Installs a systemd user-service
drop-in selecting the local daemon. The upstream UI and portal remain separate.

%prep
%autosetup -n credentialsd-local-%{version}
tar -xzf %{SOURCE1}
mkdir -p .cargo
cat > .cargo/config.toml <<'CONFIG'
[source.crates-io]
replace-with = "vendored-sources"
[source.vendored-sources]
directory = "cargo-vendor"
CONFIG

%build
export CARGO_HOME="$PWD/.cargo-home"
cargo build --offline --locked --release -p credentialsd

%install
install -Dpm 0755 target/release/credentialsd %{buildroot}%{_libexecdir}/credentialsd-local/credentialsd
install -d %{buildroot}%{_prefix}/lib/systemd/user/xyz.iinuwa.credentialsd.Credentials.service.d
cat > %{buildroot}%{_prefix}/lib/systemd/user/xyz.iinuwa.credentialsd.Credentials.service.d/90-local-rpm.conf <<'UNIT'
[Service]
ExecStart=
ExecStart=/usr/libexec/credentialsd-local/credentialsd
UNIT

%files
%{_libexecdir}/credentialsd-local/credentialsd
%{_prefix}/lib/systemd/user/xyz.iinuwa.credentialsd.Credentials.service.d/90-local-rpm.conf
