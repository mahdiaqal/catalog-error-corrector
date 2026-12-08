# CatalogErrorCorrector — Bounded Recovery from Published Item Descriptions

**Contribution type**

Builder → Intelligent Contracts

CatalogErrorCorrector recovers item identities from damaged categorical signatures. The leader and validators independently fetch the complete commit-pinned catalog, verify its SHA-256, and extract every item's ordered signature from prose. Validators compare the complete evidence and exact symbols. The agreed signatures determine which distinctions can survive missing or mistaken fields.

The contract calculates the minimum Hamming distance and exposes the closest pair. Public queries decode substitutions and erasures using its strict distance bound. A tie or a reading outside the bound yields no recovered ID. Duplicate and unresolved signatures disable recovery.

The demonstration uses fictional exhibit items. Their signatures have minimum distance four. One incorrect symbol and one erasure can be recovered together because twice one error plus one erasure is below four.

StudioNet finalized the deployment and catalog compilation with validator majority agreement. The live decoder recovered EMBER from `10?0` and withheld a result for both a tie and a unique nearest match outside the guarantee. GenVM lint and five local tests passed, including 756 small codebook-and-reading combinations.

- [Repository](https://github.com/mahdiaqal/catalog-error-corrector)
- [StudioNet contract](https://explorer-studio.genlayer.com/address/0x0581D3244188E3EA66464f2b9Cb490DccD7B23c3)
- [Live proof and receipts](LIVE_PROOFS.md)
