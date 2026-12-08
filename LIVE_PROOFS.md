# StudioNet verification

The deployed code matched the published source. The compilation record matched the complete pinned catalog and all three extracted signatures. The separation was four and the reported closest pair was EMBER and FERN.

| Operation | Receipt | Agree votes |
| --- | --- | ---: |
| Deployment | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0xc8d8b60b6c03b072be30407b6e06372b9826887bda9133cc5ea32f09840d00b3) | 4 |
| Compile catalog | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x0cc287d40bda48fdcb3b24b14b9b20ddb0a7292d15df7df551ba60e9dc036342) | 3 |

| Reading | Result | Recovered item | Known disagreements | Erasures |
| --- | --- | --- | ---: | ---: |
| `10?0` | `CORRECTED` | EMBER | 1 | 1 |
| `0011` | `TIED` | — | 2 | 0 |
| `0120` | `OUTSIDE_BOUND` | — | 2 | 0 |

Run `npm ci` and `node scripts/live.mjs --verify-only` to recheck the receipts and decoder.

- [Deployed contract](https://explorer-studio.genlayer.com/address/0x0581D3244188E3EA66464f2b9Cb490DccD7B23c3)
- [Exact deployed source](https://github.com/mahdiaqal/catalog-error-corrector/blob/c43dd382e38c83adf9399e2385d724c3c5124374/contracts/CatalogErrorCorrector.py)
- [Complete catalog, decoder results, and receipts](PROOFS.json)
