# IDA architectural demonstration (preliminary)

Educational scaffold inspired by IDA / IDA+ (NDSS 2024), not the original research implementation. Demonstrates separation of keyless measurement and authentication, interrupt-aware monitoring, and invalidation on writes to measured memory.

## Contents
- `model/ida.py`: executable Python reference model using SHA3-256 and HMAC-SHA-256.
- `rtl/ida_monitor.sv`: illustrative synthesizable control skeleton; no hash core or processor integration.
- `model/monitor.smv`: abstract finite-state model and example LTL properties for NuSMV/nuXmv.
- `tests/test_ida.py`: functional tests.

Run `python3 -m unittest discover -s tests -v` from the repository root. Optional: `nuXmv model/monitor.smv`.

## Scope and limitations
The Python model assumes trusted memory-read events and trusted interrupt notifications; its private key is not isolated in hardware. The RTL assumes trusted completion and fault signals, and does not implement memory traversal, digest binding, key storage, interrupt context protection, DMA integration, nonce replay protection, or between-session TOCTOU tracking. The abstract formal model serializes events and does not establish equivalence to RTL. Its properties are illustrative, not the paper's verified specifications. No production security claim is made. Python tests were run; RTL simulation and model checking have not been performed. Do not deploy as a security mechanism.

Before publishing, confirm authorship, licensing, and the exact protocol against the original paper and implementation. No license is assigned by this scaffold.
