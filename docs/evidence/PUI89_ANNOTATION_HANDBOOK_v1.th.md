## วัตถุประสงค์และขอบเขตหลักฐาน
กำหนดป้ายกำกับสำหรับพื้นที่ส่วนกลางที่ได้รับอนุญาตเท่านั้น เอกสารนี้เป็น SPECIFIED และไม่ได้อนุมัติให้เก็บภาพผู้อยู่อาศัย

## งานหลัก
- `scene`: corridor, lobby, door, lift, ramp, blocked_walkway, clear_walkway, unknown
- `privacy`: cleared, blur_required, exclude, unknown
- สิ่งกีดขวางที่ไม่ระบุตัวบุคคล: cart, package, furniture, spill, door_leaf, unknown

## Metadata และกฎ
ต้องมีหนังสืออนุญาต/ฐานกฎหมาย, building/site/zone ID, ตำแหน่งกล้อง, sensor model/origin, modality RGB/depth/thermal, แสงและผล privacy review ใช้เฉพาะ lobby, corridor, lift lobby, door และพื้นที่ส่วนกลางที่ได้รับอนุญาต ห้ามถ่ายห้องพัก หน้าจอ จดหมาย ชื่อ บัตร/รหัสผ่าน หรือเอกสารอ่อนไหว ใบหน้าและบุคคลที่ระบุตัวได้ต้องลดข้อมูลหรือเบลอตามฐานกฎหมาย ห้าม face recognition, profiling หรือ enforcement

## QC และความปลอดภัย
ตรวจ privacy ก่อนติดป้าย ตรวจการเบลอและการลด metadata แยกอาคาร/พื้นที่/session เดียวกันไว้ใน split เดียว ป้ายกำกับฉากไม่ใช่หลักฐานว่าหุ่นยนต์นำทางหรือ deploy ได้จริง