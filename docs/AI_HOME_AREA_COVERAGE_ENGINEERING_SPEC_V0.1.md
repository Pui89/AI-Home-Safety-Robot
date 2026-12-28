# AI HOME — Area Coverage Engineering Specification v0.1

**Status:** Requirement baseline; numerical performance NOT established.

**Capacity rule: 1 floor / 1 robot.** The 150 m² target applies to one robot serving one accessible indoor floor only. It does not mean one robot covers multiple floors.

## Dependencies
Navigation/localisation; map quality; drive traction and stopping; obstacle handling; sensor modality/FOV/range/occlusion; event-specific detection envelope; patrol scheduler; usable battery energy; average/peak power; charging return success; uptime and declared operating domain.

## Required metrics
- Mapped area (m²)
- Accessible area (m²)
- Patrolled area (m²) within defined time window
- Observed area (m²) per sensor modality and data-quality threshold
- Unknown/unobserved area (m²) and reason codes
- Patrol completion ratio and coverage-gap distribution
- Patrol duration, distance and energy use
- Return-to-dock success and reserve energy
- Localisation error, map drift, contacts and fault/recovery events

No coverage percentage or guaranteed detection rate is specified until a representative test protocol and thresholds are frozen. Area in square metres alone is not a sensor-performance metric.
