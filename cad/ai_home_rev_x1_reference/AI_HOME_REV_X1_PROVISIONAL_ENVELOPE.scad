// PUI89 AI HOME Rev X1 — provisional reference envelope only.
// Units: mm. Not a component assembly and not approved for manufacture.
width_x = 270;
depth_y = 320;
height_z = 304;
show_reference_envelope = true;
show_datum_axes = false; // Enable for viewport inspection; keep off for envelope-only STL audit.
echo("STATUS=PROVISIONAL_OWNER_TARGET_NOT_VALIDATED_NOT_FOR_MANUFACTURE");
echo("BBOX_XYZ_MM", width_x, depth_y, height_z);
if (show_reference_envelope) {
    color([0.25,0.55,0.85,0.18]) translate([-width_x/2, -depth_y/2, 0]) cube([width_x, depth_y, height_z], center=false);
}
if (show_datum_axes) {
    axis_len = 180;
    axis_r = 1.2;
    color([0.85,0.15,0.15]) rotate([0,90,0]) cylinder(h=axis_len, r=axis_r, center=true, $fn=16);
    color([0.15,0.65,0.2]) rotate([90,0,0]) cylinder(h=axis_len, r=axis_r, center=true, $fn=16);
    color([0.15,0.3,0.9]) cylinder(h=axis_len, r=axis_r, center=true, $fn=16);
}
