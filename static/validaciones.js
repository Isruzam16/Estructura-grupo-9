// VALIDACIONES MEJORADAS PARA RESERVAS DE HOTEL
document.addEventListener('DOMContentLoaded', function() {
    const formulario = document.querySelector('form');

    // NUEVA FUNCIÓN - Validación de nombres
    function validarNombre(nombre) {
        if (!nombre || nombre.trim() === '') {
            return false;
        }
        // Permite letras, espacios, acentos y ñ
        const regex = /^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$/;
        return regex.test(nombre.trim());
    }

    if (formulario) {
        formulario.addEventListener('submit', function(event) {
            const huespedInput = document.getElementById('huesped');
            const nochesInput = document.getElementById('noches');
            const tarifaInput = document.getElementById('tarifa');

            const huesped = huespedInput.value;
            const nochesValor = nochesInput.value.trim();
            const tarifaValor = tarifaInput.value.trim();

            // VALIDACIÓN NUEVA - Nombre del huésped
            if (!validarNombre(huesped)) {
                alert('❌ El nombre del huésped solo puede contener letras y espacios (no se permiten números ni caracteres especiales)');
                huespedInput.focus();
                event.preventDefault();
                return false;
            }

            // Validar huésped no vacío
            if (!huesped.trim()) {
                alert('❌ El nombre del huésped es obligatorio');
                huespedInput.focus();
                event.preventDefault();
                return false;
            }

            // Validar noches
            if (isNaN(nochesValor) || nochesValor === '') {
                alert('❌ El número de noches debe ser un valor numérico');
                nochesInput.focus();
                event.preventDefault();
                return false;
            }

            const noches = parseInt(nochesValor);
            if (noches <= 0) {
                alert('❌ El número de noches debe ser mayor a 0');
                nochesInput.focus();
                event.preventDefault();
                return false;
            }

            // Validar tarifa
            if (isNaN(tarifaValor) || tarifaValor === '') {
                alert('❌ La tarifa debe ser un valor numérico');
                tarifaInput.focus();
                event.preventDefault();
                return false;
            }

            const tarifa = parseFloat(tarifaValor);
            if (tarifa <= 0) {
                alert('❌ La tarifa debe ser mayor a 0');
                tarifaInput.focus();
                event.preventDefault();
                return false;
            }

            return true;
        });
    }
});