console.log("🚀 Ride Booking JS LOADED");


frappe.ui.form.on("Ride Booking", {
    rate(frm) {
        update_total_amount(frm);
    },

    // ✅ THIS RUNS WHEN A ROW IS DELETED
    items_remove(frm) {
        update_total_amount(frm);
    }
});

frappe.ui.form.on("Ride Booking Item", {
    distance(frm, cdt, cdn) {
        update_total_amount(frm);
    }
});

function update_total_amount(frm) {
    let total_distance = 0;

    (frm.doc.items || []).forEach(row => {
        total_distance += flt(row.distance);
    });

    let amount = flt(frm.doc.rate) * total_distance;

    frm.set_value("total_amount", amount);
    frm.refresh_field("total_amount");
}

