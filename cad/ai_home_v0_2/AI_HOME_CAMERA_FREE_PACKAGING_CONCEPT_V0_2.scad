// PUI89 AI HOME — camera-free packaging concept v0.2
// Units: mm. CONCEPT / PACKAGING ENVELOPES ONLY / NOT FOR MANUFACTURE.
// Four-wheel indoor robot. All internal blocks are placeholders, not selected components.
// Validate with OpenSCAD CLI: openscad -o preview.stl AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.scad
$fn = 48;

// Locked external design study envelope from current product brief.
W = 260; D = 315; H = 334;
// Explicitly provisional packaging assumptions; change only with evidence.
shell_wall = 2.5;
base_z = 18;
wheel_d = 64; wheel_w = 24; wheel_x = 80; wheel_y = 122;
wheel_z = 34;
battery_w = 132; battery_d = 88; battery_h = 42;
compute_w = 92; compute_d = 76; compute_h = 28;
sensor_w = 58; sensor_d = 38; sensor_h = 24;
bumper_t = 8; bumper_h = 34;

module outer_envelope() {
    color([0.15,0.35,0.55,0.14])
    translate([-W/2,-D/2,0]) cube([W,D,H]);
}
module chassis_deck() {
    color("slategray") translate([-W/2+12,-D/2+12,base_z])
        cube([W-24,D-24,8]);
}
module wheel_placeholder(x,y) {
    // Cylinders are visual envelopes only; axis orientation represents a packaging study.
    color("dimgray") translate([x,y,wheel_z]) rotate([90,0,0])
        cylinder(d=wheel_d,h=wheel_w,center=true);
    color("orange") translate([x,y,wheel_z]) cube([wheel_d+10,wheel_w+8,18],center=true);
}
module battery_envelope() {
    color([0.1,0.35,0.8,0.65])
    translate([-battery_w/2,-battery_d/2,base_z+18])
        cube([battery_w,battery_d,battery_h]);
}
module compute_envelope() {
    color([0.15,0.65,0.35,0.65])
    translate([-compute_w/2,-compute_d/2,base_z+78])
        cube([compute_w,compute_d,compute_h]);
}
module sensor_head() {
    // Camera-free candidate sensor zone: radar/ToF/ultrasonic; exact parts TBD.
    color([0.7,0.45,0.1,0.65])
    translate([-sensor_w/2,-sensor_d/2,H-52])
        cube([sensor_w,sensor_d,sensor_h]);
}
module antenna_keepouts() {
    // RF keep-out placeholders; not antenna geometry or RF performance evidence.
    color([0.75,0.1,0.75,0.25]) {
      translate([-W/2+18,D/2-22,H-80]) cube([18,12,55]);
      translate([W/2-36,D/2-22,H-80]) cube([18,12,55]);
    }
}
module bumper_envelopes() {
    color("gold") {
      translate([-W/2,-D/2,base_z+24]) cube([W,bumper_t,bumper_h]);
      translate([-W/2,D/2-bumper_t,base_z+24]) cube([W,bumper_t,bumper_h]);
      translate([-W/2,-D/2,base_z+24]) cube([bumper_t,D,bumper_h]);
      translate([W/2-bumper_t,-D/2,base_z+24]) cube([bumper_t,D,bumper_h]);
    }
}
module internal_keepout() {
    // No final enclosure panels are modelled. This transparent box shows max envelope.
    color([0.2,0.6,0.9,0.05])
      translate([-W/2,-D/2,base_z+8]) cube([W,D,H-base_z-8]);
}
module concept_assembly() {
    // Background modifier keeps the reference envelope visible in preview but out of exported solids.
    %outer_envelope();
    chassis_deck();
    wheel_placeholder(-wheel_x,-wheel_y);
    wheel_placeholder(wheel_x,-wheel_y);
    wheel_placeholder(-wheel_x,wheel_y);
    wheel_placeholder(wheel_x,wheel_y);
    battery_envelope();
    compute_envelope();
    sensor_head();
    antenna_keepouts();
    bumper_envelopes();
    %internal_keepout();
}
concept_assembly();

// Design notes:
// * The four wheel pods, chassis plate, battery, compute, sensor and RF blocks are envelopes.
// * Drive topology, wheel diameter, track, wheelbase, motor/gearbox, brakes and materials are TBD.
// * Camera-free does not mean sensor-free: radar/ToF/ultrasonic, IMU, encoders, bumpers,
//   cliff sensing, battery telemetry and local radio interfaces require exact-model selection.
// * Do not use this model for machining, printing, fit claims, mass properties or safety claims.
