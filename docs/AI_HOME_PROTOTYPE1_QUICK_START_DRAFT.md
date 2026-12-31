# AI HOME Prototype 1 — Quick-Start and User Guide Draft

**Document status:** PRE-PROTOTYPE DRAFT — NOT A RELEASED USER MANUAL  
**Product identifier:** AIH-X1-001  
**Revision:** Draft 0.1  
**Release decision:** NOT FOR OPERATION / NOT FOR SALE / NOT FOR INSTALLATION

## 1. Purpose and intended use

AI HOME is being developed as a local home-awareness robot intended to report selected environmental changes and support human review. The product has not reached a verified prototype. This draft does not provide operating instructions and must not be used to commission or operate hardware.

AI HOME is not a certified fire, smoke, carbon-monoxide, gas, flood or medical alarm. It must never replace certified alarms, emergency services or human supervision.

## 2. Coverage planning rule

The current planning target is one robot per 150 m² of accessible indoor floor area, rounded up separately for each floor. A multi-floor building is calculated floor by floor. This is a planning assumption, not a validated coverage guarantee; actual coverage requires physical trials.

## 3. Privacy requirements

- Face recognition, resident identification by face and face-based tracking are prohibited.
- Each image-capable camera must have its own opaque, manually operated physical shutter.
- Each camera must also have an independent hardware capture-inhibit path.
- Software, AI, voice, network and remote commands must never open a physical shutter or bypass capture inhibit.
- A closed, unknown or faulted privacy state must block capture.
- The hardware privacy design and physical capture-path tests are not yet complete. Do not assume camera privacy protection is available on a prototype.

Microphone hardware and its independent physical/electrical mute path are not approved. No microphone capture capability is claimed.

## 4. Power, charging and movement

The battery, BMS, charger, drive hardware, emergency-stop chain and motor-disable interlock have not been qualified or physically verified. There are no approved user power-on, charging, transport or movement procedures in this draft.

Do not connect a battery, charger or external power source; do not energise, move, disassemble or attempt to repair any development hardware under this document.

## 5. Installation and commissioning

Installation location, mounting, floor transitions, docking position, Wi-Fi/network configuration, camera placement and commissioning steps are all pending the final hardware and software revision. No installation or commissioning procedure is released.

## 6. Alerts and human review

Software reference layers can validate supplied observations and prepare review-only event records. They do not establish sensor accuracy, certified alarm behaviour, remote delivery or physical response. A software status or notification proposal is not proof that an environmental hazard is present or absent.

## 7. Maintenance and troubleshooting

No user-serviceable parts, maintenance interval, battery replacement procedure or repair procedure has been approved. Do not open the enclosure or attempt maintenance. Any future service procedure must be tied to the released hardware revision, exact component list and safety assessment.

## 8. Release information still required

Before this becomes a released manual, PUI89 must complete and approve:
- final native CAD, assembly, drawings and product configuration;
- exact component MPNs, manufacturer datasheets and Non-China COO/ownership evidence;
- electrical, battery, thermal and charging design verification;
- physical emergency-stop, drive isolation and manual recovery verification;
- per-camera shutter and independent hardware capture-inhibit verification;
- EMC, ingress, durability and mobility verification;
- installation, commissioning, operation, cleaning, maintenance, troubleshooting and emergency procedures;
- support contact, warranty, returns and applicable market compliance information.

**This document is a content draft only. It does not authorize product use, shipment, installation, purchase, fabrication or manufacturing release.**
