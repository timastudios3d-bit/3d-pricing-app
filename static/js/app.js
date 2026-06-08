
function calcular() {

    let precioKg =
        parseFloat(document.getElementById("material").value) || 0;

    let gramos =
        parseFloat(document.getElementById("gramos").value) || 0;

    let horas =
        parseFloat(document.getElementById("horas").value) || 0;

    let ganancia =
        parseFloat(document.getElementById("ganancia").value) || 0;

    let extras = 0;

    document.querySelectorAll(".extra-check").forEach(extra => {
        if (extra.checked) {
            extras += parseFloat(extra.value);
        }
    });

    let material = (gramos / 1000) * precioKg;
    let electricidad = horas * 0.03;

    let recupero = gramos <= 10 ? 1 : gramos <= 39 ? 2 : 3;
    let mantenimiento = gramos <= 10 ? 0.30 : gramos <= 39 ? 0.50 : 1.00;

    let subtotal =
        material +
        electricidad +
        recupero +
        mantenimiento +
        extras;

    let total = subtotal * (1 + ganancia / 100);

    let uyu = total * 40;
    let sugerido = Math.ceil(total);

    // guardamos para luego usar en guardar
    window.ultimoPresupuesto = {
        total: total,
        gramos: gramos,
        material: precioKg
    };

    document.getElementById("usd").innerHTML = "USD: " + total.toFixed(2);
    document.getElementById("uyu").innerHTML = "UYU: " + uyu.toFixed(0);
    document.getElementById("redondeado").innerHTML = "Precio sugerido: USD " + sugerido;
}

async function guardarPresupuesto() {

    if (!window.ultimoPresupuesto) {
        alert("Primero calcula el presupuesto");
        return;
    }

    let impresora = document.getElementById("impresora").value;

    await fetch("/guardar_presupuesto", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            impresora_id: impresora,
            gramos: window.ultimoPresupuesto.gramos,
            material: window.ultimoPresupuesto.material,
            costo: window.ultimoPresupuesto.total,
            precio: window.ultimoPresupuesto.total
        })
    });

    alert("Presupuesto guardado ✔");
}