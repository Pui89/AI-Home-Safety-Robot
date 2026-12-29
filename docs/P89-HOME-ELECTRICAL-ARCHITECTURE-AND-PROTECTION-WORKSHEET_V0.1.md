# AI HOME — Electrical Architecture & Protection Worksheet V0.1
**29 Dec 2026 | GPT engineering proposal | NOT approved to energise or manufacture**

## Power-domain proposal
PACK (chemistry / series count / voltage TBD) -> pack fuse close to positive terminal (rating, I²t, interrupt rating TBD) -> lockable DC service disconnect -> DC-rated main contactor K1 (voltage + prospective fault current rated) -> separately protected motor-driver branches and protected DC/DC branches for compute, navigation, sensors and radio. Camera branch only if fitted, with independent hardware power cut. Charge inlet requires charge interlock and reverse-current protection.
Dual-channel NC E-STOP -> safety relay/controller -> K1 coil AND independent motor-driver inhibit; K1 feedback/mirror contact -> EDM loop. Manual reset is separate from motion command; reset never starts movement.
Safety chain must not depend on Linux, ROS 2, Wi-Fi, app, cloud, AI or one MCU. Final design needs machinery-safety review for DC switching, inductive suppression, welded contacts, common-cause faults, reset and stopping behaviour.

## Exact catalogue candidates — research only
| Function | Exact candidate | Published screening facts | Disposition |
|---|---|---|---|
| E-stop relay | Pilz PNOZ X2.8P 787301 | 24 VAC/DC; dual-channel input options; 3 NO safety contacts + 1 NC auxiliary; manual/automatic start | Candidate only. Verify output DC duty, K1 coil interface, reset/EDM, lifecycle and factory/COO/ownership. |
| E-stop relay alternative | Pilz PNOZ X2.8P 777302 | 24–240 VAC/DC; 3 NO + 1 NC | Candidate only; broader input range not required unless design says so. |
| Low-current 5V rail | TRACO TSR 1-2450 | 6.5–36V input, 5V/1A, 94% typical, non-isolated, short-circuit protection | Not adequate as compute peak or safety supply. HOLD. |
| Main fuse holder | Littelfuse 04980921GXM5 | Inline MIDI holder, 32VDC max, holder up to 200A; fuse sold separately | Holder rating is not fuse rating. HOLD. |
| DC contactor | None released | Must interrupt DC at max pack voltage and prospective fault current; feedback needed | HOLD; no AC contactor/automotive relay substitution. |

No candidate has passed the strict no-China rule. Brand nationality, catalogue or distributor stock location is not COO evidence. Delivered-unit COO, legal entity, beneficial ownership/control, actual factory, sub-tier/material/equipment origin and authorised distribution proof remain mandatory.

## Protection coordination — inputs still missing
Do not assign fuse amperes or wire size until the design has: full-charge/minimum pack voltage; chemistry/topology; cell and pack short-circuit current; BMS trip curves; each branch continuous/peak/startup/stall/regen current; wire length/material/insulation/temperature/bundling; connector derating; fuse DC interrupt rating/time-current/I²t; contactor DC make/break and life data; charger interlock and reverse-current behaviour.
**No fuse ampere value is assigned.** Any value now would be false precision.

## Preliminary load facts (incomplete)
- Hokuyo UST-10LX candidate: 10–30V, ≤150mA, 450mA startup. At 12V: ≤1.8W steady, 5.4W startup.
- SICK TiM571 candidate: 9–28V, 4W typical; max/design demand not evidenced here.
- maxon DCX16S 6V family screening: 0.65A nominal / 1.48A stall per motor; 3.9W / 8.88W per motor at 6V. Four motors: 15.6W nominal / 35.52W stall before driver loss. Not exact configured motor ratings.
- Compute, carrier, radio, cliff/bumper/ToF/IMU/encoders: exact MPN and power profiles not selected.
- Camera: decision unresolved. If fitted, physical opaque shutter + independent position feedback + separate hardware power cut + data-path inhibit; fail closed. If omitted, document no image-capture path.

## E-stop interface
Dual NC channels; mechanically latching reachable actuator; monitored manual reset; K1 final switching element DC-rated; independent driver inhibit; external device monitoring (EDM); reset cannot move robot. Verify channel open/cross-short/short-to-rail, safety supply loss, controller hang, communication loss, welded contact simulation, reset held and power restoration. Torque removal does not prove stopping: coast/brake behaviour needs separate analysis.

## Camera privacy interface (conditional)
Default OFF / shutter closed; full optical occlusion; position feedback; independent camera power and data isolation; any fault/disagreement closes shutter and inhibits power/data. Test optical leakage, rail voltage/current, bus/network frame absence, stuck feedback faults. No face identification.

## Status
GPT-CLOSED: block architecture, fault-containment requirements, candidate catalogue screen and missing-input checklist.
HOLD: pack/BMS/charger/contactor/fuse/driver/DC-DC selection, protection coordination, wiring sizes, COO/ownership and safety assessment.
NOT RUN: fault injection, E-stop stopping, shutter, thermal/EMC/charging tests.
NOT APPROVED: energisation, purchase, fabrication, manufacturing release or certification.

## Official sources
- Pilz 787301: https://www.pilz.com/en-US/eshop/product/787301
- Pilz manual: https://www.pilz.com/download/open/PNOZ_X2_8P_Operat_Manual_1004082-EN-17.pdf
- TRACO TSR 1-2450: https://www.tracopower.com/de/model/tsr-1-2450
- Littelfuse 04980921GXM5: https://www.littelfuse.com/498-IL
- Hokuyo UST-10LX: https://www.hokuyo-aut.jp/search/single.php?serial=167
- SICK TiM571: https://www.sick.com/media/pdf/9/49/849/dataSheet_TiM571-9950101S01_1079742_en.pdf
- maxon DCX16S: https://www.maxongroup.com/medias/sys_master/root/8882577244190/EN-21-341.pdf
