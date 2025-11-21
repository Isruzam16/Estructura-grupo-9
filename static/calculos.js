// CÁLCULOS AUTOMÁTICOS EN TIEMPO REAL (FRONTEND)
document.addEventListener('DOMContentLoaded', function() {
    const nochesInput = document.getElementById('noches');
    const tarifaInput = document.getElementById('tarifa');
    const totalSpan = document.getElementById('totalCalculado');

    function calcularTotal() {
        const noches = parseFloat(nochesInput.value) || 0;
        const tarifa = parseFloat(tarifaInput.value) || 0;
        const total = noches * tarifa;

        totalSpan.textContent = total.toFixed(2);
    }

    // Calcular en tiempo real
    if (nochesInput && tarifaInput && totalSpan) {
        nochesInput.addEventListener('input', calcularTotal);
        tarifaInput.addEventListener('input', calcularTotal);

        // Calcular inicialmente si hay valores en edición
        calcularTotal();
    }
});