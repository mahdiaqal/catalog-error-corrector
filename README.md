# CatalogErrorCorrector

Decode a damaged catalog signature using a codebook extracted from published item descriptions. Deploy with a commit-pinned GitHub JSON path and SHA-256. The catalog supplies two to eight items and two to eight ordered fields with three allowed categories each.

Anyone can call `compile()`. The leader and validators independently retrieve the full catalog, check its bytes, and use an LLM to classify the descriptions into exact canonical signatures. Validators compare the full source and every symbol. Missing categories and duplicate signatures produce `UNRESOLVED` and `COLLISION` respectively.

`get_catalog()` returns the source, signatures, minimum Hamming distance and a pair attaining it. `decode(reading)` accepts symbols `0`, `1`, `2` and erasures marked `?`. It returns an item only when twice the known disagreements plus the number of erasures is strictly below the codebook's minimum distance. Ties and readings outside that bound withhold an answer. The guarantee uses the catalog signatures and this bounded error model.

Run `pip install -r requirements-dev.txt`, `genvm-lint check contracts/CatalogErrorCorrector.py`, and `python -m pytest tests -q`.

[StudioNet verification](LIVE_PROOFS.md) · [Submission text](SUBMISSION.md)
