# Fedora RPM draft

The RPM installs a separate daemon and systemd user drop-in. It requires the
upstream credentialsd package for the UI, D-Bus activation and portal metadata.
The experimental patched desktop portal remains a separate prerequisite.

From a clean checkout, with cargo and rpm-build installed:

    bash packaging/fedora/prepare-sources.sh
    mkdir -p "$HOME/rpmbuild/SOURCES"
    cp rpm-sources/*.tar.gz "$HOME/rpmbuild/SOURCES/"
    rpmbuild -bb packaging/fedora/credentialsd-local.spec

The source preparation uses the committed HEAD and downloads Cargo dependencies.
RPM builds use the generated vendored source archive offline.

Before testing the RPM on this machine, remove the earlier user override
`~/.config/systemd/user/xyz.iinuwa.credentialsd.Credentials.service.d/90-hybrid-local.conf`
and run `systemctl --user daemon-reload` and restart the credentials service.
Keep a backup of that override for rollback. The user override takes precedence
over the packaged drop-in until it is moved aside.

A local Fedora 45 x86_64 build has been produced. Its RPM digests and
shared-library dependency metadata were checked. The RPM is unsigned and has
not been installed or tested as a service. The local build used extracted RPM
tools and bypassed build dependency checks, so a standard Fedora build remains
to be validated.
