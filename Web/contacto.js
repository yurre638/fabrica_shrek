// Maneja el envío del formulario de contacto
// Función que se ejecuta al enviar el formulario
function enviarFormulario(event) {

    // Evitamos que se recargue la página
    event.preventDefault();

    // Mostramos un mensaje de confirmación
    document.getElementById("confirmacion").textContent =
        "Thank you! | ¡Gracias! | Grrr! (Ogre | Ogro)";

}