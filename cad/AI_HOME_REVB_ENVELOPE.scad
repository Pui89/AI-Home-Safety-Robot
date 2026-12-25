// PUI89 AI HOME Rev B — external envelope / packaging reference only
// Units: millimetres. Not a manufacturing-ready chassis or validated mechanical design.
// Nominal complete external envelope: 270 W x 320 D x 304 H.
// Wheel geometry, wall thickness, fasteners, material and mounting features remain TBD.

$fn = 48;

width = 270;
depth = 320;
height = 304;
shell_visual_thickness = 2;

module external_envelope() {
    color([0.72, 0.76, 0.82, 0.28])
        cube([width, depth, height], center = true);
}

module centreline_reference() {
    color([0.9, 0.2, 0.15, 0.9]) {
        cube([1, depth, 1], center = true);
        cube([width, 1, 1], center = true);
    }
}

module provisional_internal_keepout() {
    // Illustrative zones only; not component dimensions or mounting geometry.
    color([0.2, 0.45, 0.85, 0.16])
        translate([0, 0, -height * 0.28])
            cube([width - 30, depth - 40, height * 0.30], center = true);
    color([0.2, 0.75, 0.45, 0.12])
        translate([0, 0, height * 0.08])
            cube([width - 40, depth - 60, height * 0.32], center = true);
}

module envelope_edges() {
    color([0.15, 0.18, 0.22, 1])
        difference() {
            cube([width, depth, height], center = true);
            cube([width - shell_visual_thickness,
                  depth - shell_visual_thickness,
                  height - shell_visual_thickness], center = true);
        }
}

external_envelope();
provisional_internal_keepout();
centreline_reference();
envelope_edges();

// Before design freeze: replace this envelope study with a fully constrained assembly,
// verified component models, tolerance stack-up, wheel sweep, CG and service clearances.
