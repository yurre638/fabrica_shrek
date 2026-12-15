// Función para mostrar y ocultar las características
function mostrarCaracteristicas(id) {

    // Buscamos las características del modelo
    let caracteristicas = document.getElementById(id);

    // Añadimos o eliminamos la clase visible
    caracteristicas.classList.toggle("visible");
}