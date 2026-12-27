# Local credentialsd fork

Base: upstream v0.4.0 (3659aa6).

## Changes

- bluez-async 0.8.2 accepts adapters with non-USB modaliases. USB metadata is
  optional for discovery; unrecognized metadata is represented by zero IDs.
- libwebauthn 0.11.0 skips silent assertion preflight for authenticators
  advertising credProtect. The full assertion still uses the original
  allow-list and normal user verification. This accommodates passkey-tpm's
  intentional refusal to disclose credentials without verification.

The two modified crates live under `local-crates/` and are selected by
`[patch.crates-io]` in the workspace manifest. The UI is unmodified.

## Build

Install the upstream build dependencies described in BUILDING.md, then run
`cargo build --locked -p credentialsd`. For a production build use
`cargo build --locked --release -p credentialsd`.

The experimental xdg-desktop-portal is still required by this release.
It is maintained separately by the upstream project. The local fork does not
include a portal replacement or an RPM installer.

## Validation

On Fedora with a Bluetooth adapter reporting a bluetooth: modalias and a
passkey-tpm virtual authenticator, the local patches were tested with Firefox.
The user confirmed authentication works. Test registration and authentication
with both a TPM credential and a phone QR before submitting changes upstream.
