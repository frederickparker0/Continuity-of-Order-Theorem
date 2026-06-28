# COT Transition-Front MMS Public Reconnection Source Route Protocol Packet v0.1

status: mms_public_reconnection_source_route_protocol_packet_frozen_no_score
packet_id: TF101_MMS_PUBLIC_RECONNECTION_SOURCE_ROUTE_PROTOCOL_PACKET_V0_1
timestamp_local: 2026-06-28T00:39:58-04:00
source_family: observed magnetic reconnection plasma source route

## Purpose

Freeze TF101 as a no-score public source-route/protocol packet for MMS burst observations around the 2015-10-16 reconnection event window.

This packet does not admit plasma evidence. It only replaces the TF100 unknown-source blocker with a named public source route and a stricter next gate: local manifest, hashes, and source-admission decision before adapter admission.

## Upstream Lock

```text
TF100_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_V0_1
```

## Source Route Decision

```text
PUBLIC_MMS_SOURCE_ROUTE_INDEXED
SOURCE_ADMISSION_NOT_FROZEN
LOCAL_FILE_MANIFEST_AND_HASHES_REQUIRED
```

## Dataset IDs

- MMS1_FGM_BRST_L2@0
- MMS1_FGM_BRST_L2@1
- MMS1_FPI_BRST_L2_DES-MOMS
- MMS1_FPI_BRST_L2_DIS-MOMS

## CDAWeb Metadata Routes

- https://cdaweb.gsfc.nasa.gov/hapi/info?id=MMS1_FGM_BRST_L2%400
- https://cdaweb.gsfc.nasa.gov/hapi/info?id=MMS1_FGM_BRST_L2%401
- https://cdaweb.gsfc.nasa.gov/hapi/info?id=MMS1_FPI_BRST_L2_DES-MOMS
- https://cdaweb.gsfc.nasa.gov/hapi/info?id=MMS1_FPI_BRST_L2_DIS-MOMS

## MMS SDC Public Source Directories

- https://lasp.colorado.edu/mms/sdc/public/data/mms1/fgm/brst/l2/2015/10/16/
- https://lasp.colorado.edu/mms/sdc/public/data/mms1/fpi/brst/l2/des-moms/2015/10/16/
- https://lasp.colorado.edu/mms/sdc/public/data/mms1/fpi/brst/l2/dis-moms/2015/10/16/

## Candidate Event-Window Files

- mms1_fgm_brst_l2_20151016130224_v4.18.1.cdf
- mms1_fgm_brst_l2_20151016130334_v4.18.1.cdf
- mms1_fgm_brst_l2_20151016130524_v4.18.1.cdf
- mms1_fgm_brst_l2_20151016130904_v4.18.1.cdf
- mms1_fpi_brst_l2_des-moms_20151016130224_v3.3.0.cdf
- mms1_fpi_brst_l2_des-moms_20151016130334_v3.3.0.cdf
- mms1_fpi_brst_l2_des-moms_20151016130524_v3.3.0.cdf
- mms1_fpi_brst_l2_des-moms_20151016130904_v3.3.0.cdf
- mms1_fpi_brst_l2_dis-moms_20151016130224_v3.3.0.cdf
- mms1_fpi_brst_l2_dis-moms_20151016130334_v3.3.0.cdf
- mms1_fpi_brst_l2_dis-moms_20151016130524_v3.3.0.cdf
- mms1_fpi_brst_l2_dis-moms_20151016130904_v3.3.0.cdf

## Required Protocol Fields

- source_admission
- phi_D
- Gamma_D
- time_state_ordering
- pre_event_fields
- future_target
- split
- baselines
- wrong_controls
- validity_floors
- claim_boundary
- local_file_manifest_hashes

## Required Controls

- persistence_history
- domain_physics
- magnetic_topology
- source_position_geometry
- random_null
- shuffled_label
- wrong_time
- wrong_front
- wrong_orientation

## Readback-Only Variable Surface

- mms1_fgm_b_gse_brst_l2_clean
- mms1_fgm_b_gsm_brst_l2_clean
- mms1_fgm_r_gse_brst_l2
- mms1_des_numberdensity_brst
- mms1_des_bulkv_gse_brst
- mms1_des_temppara_brst
- mms1_des_tempperp_brst
- mms1_dis_numberdensity_brst
- mms1_dis_bulkv_gse_brst

## Non-Instantiation Receipt

```text
source_admission_frozen=false
local_observed_files_manifested=false
adapter_admission_allowed=false
scoring_admitted=false
promotion_language_admitted=false
evidence_import_admitted=false
cross_branch_evidence_import_admitted=false
```

## Next Gate

```text
mms_public_reconnection_local_manifest_and_source_admission_or_download_blocker
```

## Allowed Claim

```text
TF101 identifies a public observed MMS source route for future source-admission work, while keeping all adapter admission and scoring closed.
```

## Forbidden Claim

```text
TF101 admits MMS plasma evidence, computes phi/Gamma, scores COT, promotes COT, or treats magnetic reconnection as proof.
```
