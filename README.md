# Revision Scan Coverage

Compare a declared work inventory against independently verified scan receipts by exact job, revision and SHA-256 identity.

**Created and owned by Shoukhin.** An independent, portable community implementation inspired by UnlimitedBD AI V7.

## Usage

Python 3.10 or later; no third-party Python dependencies.

    python tool.py example.json
    python -m unittest -v

The command reads a bounded local JSON document, prints a JSON result and exits with status 0 for a valid evaluation (including a valid negative result). Invalid input exits with status 2. No external process, remote service or production deployment is modified.

## Input and output

See [example.json](example.json) for the synthetic input contract, [core.py](core.py) for its exact validation and decision rules, and [cases.json](cases.json) for additional successful and rejected examples. Identifiers are bounded portable labels, booleans use JSON true/false, and time-based contracts use integer seconds. The example is synthetic, not a measurement of a live system.

## Design provenance

V7 local_agent.technical checks inventory versus scan result identities before generating advice. This community edition generalizes that mechanism without including any private deployment configuration, data, credentials, or runtime state.

## Limitations

Does not decode media or verify file bytes itself. Receipts must be produced by trusted independent analyzers; no publication decision. A successful evaluation is neither a deployment acceptance certificate nor authorization for external actions.

## Tests

The test suite exercises valid and invalid contracts, CLI behavior and fail-closed cases using synthetic inputs. CI is configured for Linux and Windows on Python 3.10 and 3.13.

## License

MIT. #ArtifactIntegrity #ScanCoverage #RevisionControl #MediaQuality #Supervision #Python #OpenSource #UnlimitedbdLabs
