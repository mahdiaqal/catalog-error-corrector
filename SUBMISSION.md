# CatalogErrorCorrector — Bounded Recovery from Published Item Descriptions

**Contribution type**

Builder → Intelligent Contracts

CatalogErrorCorrector recovers item identities from damaged categorical signatures. The leader and validators independently fetch the complete commit-pinned catalog, verify its SHA-256, and extract every item's ordered signature from prose. Validators compare the complete evidence and exact symbols. The agreed signatures determine which distinctions can survive missing or mistaken fields.

The contract calculates the minimum Hamming distance and exposes the closest pair. Public queries decode substitutions and erasures using its strict distance bound. A tie or a reading outside the bound yields no recovered ID. Duplicate and unresolved signatures disable recovery.

The demonstration uses fictional exhibit items. Their signatures have minimum distance four. One incorrect symbol and one erasure can be recovered together because twice one error plus one erasure is below four.
