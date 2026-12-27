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
Keep a backup of that override for rollback. The RPM has not yet been built or
installed on Fedora.
