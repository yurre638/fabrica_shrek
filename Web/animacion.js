// Valentina
// Función que permite avanzar en la fabricación
function siguienteFaseValentina(id = "fabrica-valentina") {
    // Buscamos el contenedor de la fábrica
    let fabrica = document.getElementById(id);
    // Buscamos el mensaje dentro de la fábrica
    let mensaje = fabrica.querySelector(".mensaje-valentina");
    // Obtenemos la fase actual y avanzamos
    let fase_int = Number(fabrica.dataset.fase || 0);
    fase_int = fase_int + 1;
    // Primera fase: chasis
    if (fase_int == 1) {
        fabrica.classList.add("fase-1");
        mensaje.textContent = "Chasis";

    // Segunda fase: ruedas
    } else if (fase_int == 2) {
        fabrica.classList.add("fase-2");
        mensaje.textContent = "Ruedas";
    // Tercera fase: carrocería
    } else if (fase_int == 3) {
        fabrica.classList.add("fase-3");
        mensaje.textContent = "Carrocería";
    // Cuarta fase: coche terminado
    } else if (fase_int == 4) {
        fabrica.classList.add("fase-4");
        mensaje.textContent = "¡Coche listo para salir del pantano!";
    } else {
        // Reiniciamos la producción
        fabrica.className = "fabrica-valentina";
        mensaje.textContent = "Pulsa el botón para comenzar";
        fase_int = 0;
    }
    // Guardamos la fase actual de esta animación
    fabrica.dataset.fase = fase_int;
}

// Erik
// Función principal de la animación de Erik
function iniciarAnimacionErik() {
    let ctx = document.getElementById("canvas-erik").getContext("2d");
    let nombres = ["Chasis", "Motor", "Carrocería", "Pintura", "Interior", "Ruedas", "Control de calidad"];
    let x = 80;
    let fase = 0;
    let tiempo = 0;

    function rueda(posicion) {
        ctx.beginPath();
        ctx.arc(posicion, 223, 12, 0, 2 * Math.PI);
        ctx.fill();
    }
    function animar() {
        ctx.clearRect(0, 0, 1120, 270);
        // Estilo de los nombres de las fases
        ctx.fillStyle = "#173a2c";
        ctx.font = "bold 20px Arial";
        ctx.textAlign = "center";

        // Colocamos los nombres de cada fase
        for (let i = 0; i < 7; i++) {

            // Dividimos el último nombre en dos líneas
            if (i == 6) {
                ctx.fillText("Control de", 80 + i * 160, 63);
                ctx.fillText("calidad", 80 + i * 160, 87);

            } else {
                ctx.fillText(nombres[i], 80 + i * 160, 75);
            }
        }
        ctx.fillRect(0, 235, 1120, 2);

        // Las piezas bajan hasta su sitio
        let altura = Math.max(0, 120 - tiempo * 2);
        ctx.fillStyle = "gray";
        ctx.fillRect(x - 60, 213, 120, 10);
        if (fase == 1) {
            ctx.fillStyle = "black";
            ctx.fillRect(x - 52, 188 - altura, 25, 25);
        }
        if (fase >= 2) {
            ctx.fillStyle = "gray";

            if (fase > 3 || (fase == 3 && tiempo > 35)) {
                ctx.fillStyle = "green";
            }
            ctx.fillRect(x - 60, 188, 120, 30);
            ctx.fillRect(x - 35, 162, 68, 28);
            ctx.fillStyle = "lightblue";
            ctx.fillRect(x - 30, 167, 58, 21);
        }
        if (fase >= 4) {
            let y = 172;
            if (fase == 4) y = y - altura;
            ctx.fillStyle = "saddlebrown";
            ctx.fillRect(x - 23, y, 7, 16);
            ctx.fillRect(x - 23, y + 11, 17, 5);
            ctx.fillRect(x + 5, y, 7, 16);
            ctx.fillRect(x + 5, y + 11, 17, 5);
        }
        if (fase >= 5) {
            ctx.fillStyle = "black";
            rueda(x - 37);
            rueda(x + 37);
        }
        if (fase == 6 && tiempo > 25) {
            ctx.fillStyle = "green";
            ctx.font = "45px Arial";
            ctx.fillText("✓", x, 130);
        }
        tiempo++;
        if (tiempo > 80) {
            x = x + 4;

            if (x >= 80 + (fase + 1) * 160) {
                fase++;
                tiempo = 0;

                if (fase == 7) {
                    fase = 0;
                    x = 80;
                }
            }
        }
    }
    setInterval(animar, 20);
}
// Iniciamos la animación de Erik
iniciarAnimacionErik();

// Ibon
// Función principal de la animación de Ibon
function iniciarAnimacionIbon() {

    const canvas = document.getElementById("canvas-ibon");
    const ctx = canvas.getContext("2d");

    let x = 0;

    function dibujar() {

        // Limpiar el canvas
        ctx.clearRect(0, 0, 600, 200);

        // Carrocería del coche
        ctx.fillStyle = "green";
        ctx.fillRect(x, 100, 100, 30);

        // Techo
        ctx.fillStyle = "blue";
        ctx.fillRect(x + 20, 80, 60, 20);

        // Ruedas
        ctx.fillStyle = "black";

        ctx.beginPath();
        ctx.arc(x + 20, 135, 10, 0, Math.PI * 2);
        ctx.fill();

        ctx.beginPath();
        ctx.arc(x + 80, 135, 10, 0, Math.PI * 2);
        ctx.fill();

        // Mover el coche
        x += 2;

        // Volver al principio
        if (x > 600) {
            x = -100;
        }

        requestAnimationFrame(dibujar);
    }

    dibujar();
}

// Iniciamos la animación de Ibon
iniciarAnimacionIbon();

// Oier

// Función principal de la animación de Oier
function iniciarAnimacionOier() {

    const canvas = document.getElementById("canvas-oier");
    const ctx = canvas.getContext("2d");

    // Medidas del suelo y la rampa
    const SUELO = 340;
    const RAMPA_INICIO = 250;
    const RAMPA_FIN = 400;
    const RAMPA_ALTO = 70;
    const GRAVEDAD = 0.25;

    // Datos del coche (x, y = punto central entre las ruedas, abajo)
    let x, y, velX, velY, angulo, volando, haSaltado;

    function reiniciar() {
        x = -80;
        y = SUELO;
        velX = 7;
        velY = 0;
        angulo = 0;
        volando = false;
        haSaltado = false;
    }

    function actualizar() {
        x += velX;

        if (volando) {

            // En el aire: la gravedad tira hacia abajo
            velY += GRAVEDAD;
            y += velY;
            angulo += 0.008; // el morro va bajando

            // Aterrizaje
            if (y >= SUELO) {
                y = SUELO;
                velY = 0;
                angulo = 0;
                volando = false;
            }

        } else if (!haSaltado && x >= RAMPA_INICIO && x <= RAMPA_FIN) {

            // Subiendo la rampa
            let avance = (x - RAMPA_INICIO) / (RAMPA_FIN - RAMPA_INICIO);
            y = SUELO - avance * RAMPA_ALTO;
            angulo = -Math.atan(RAMPA_ALTO / (RAMPA_FIN - RAMPA_INICIO));

        } else if (!haSaltado && x > RAMPA_FIN) {

            // Se acaba la rampa: despega
            volando = true;
            haSaltado = true;
            velY = -velX * RAMPA_ALTO / (RAMPA_FIN - RAMPA_INICIO);
        }

        // Si sale de la pantalla, vuelve a empezar
        if (x > canvas.width + 100) {
            reiniciar();
        }
    }

    function dibujarEscenario() {

        // Suelo
        ctx.fillStyle = "#555";
        ctx.fillRect(0, SUELO, canvas.width, canvas.height - SUELO);

        // Rampa
        ctx.fillStyle = "#a0622d";
        ctx.beginPath();
        ctx.moveTo(RAMPA_INICIO, SUELO);
        ctx.lineTo(RAMPA_FIN, SUELO - RAMPA_ALTO);
        ctx.lineTo(RAMPA_FIN, SUELO);
        ctx.closePath();
        ctx.fill();
    }

    function dibujarRueda(px) {
        ctx.fillStyle = "black";
        ctx.beginPath();
        ctx.arc(px, -14, 14, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = "silver";
        ctx.beginPath();
        ctx.arc(px, -14, 7, 0, Math.PI * 2);
        ctx.fill();
    }

    function dibujarCoche() {
        ctx.save();
        ctx.translate(x, y);
        ctx.rotate(angulo);

        // Carrocería en forma de cuña
        ctx.fillStyle = "#173a2c";
        ctx.beginPath();
        ctx.moveTo(-65, -14);  // parte baja trasera
        ctx.lineTo(-68, -38);  // culo
        ctx.lineTo(-45, -42);
        ctx.lineTo(-10, -52);  // techo
        ctx.lineTo(15, -50);
        ctx.lineTo(40, -34);   // parabrisas
        ctx.lineTo(70, -22);   // morro afilado
        ctx.lineTo(70, -14);
        ctx.closePath();
        ctx.fill();

        // Ventanilla
        ctx.fillStyle = "#223";
        ctx.beginPath();
        ctx.moveTo(-28, -40);
        ctx.lineTo(-8, -48);
        ctx.lineTo(13, -47);
        ctx.lineTo(32, -35);
        ctx.closePath();
        ctx.fill();

        // Alerón
        ctx.fillStyle = "black";
        ctx.fillRect(-70, -52, 20, 4);
        ctx.fillRect(-62, -50, 4, 10);

        // Faro
        ctx.fillStyle = "white";
        ctx.fillRect(60, -23, 8, 4);

        dibujarRueda(-40);
        dibujarRueda(44);

        ctx.restore();
    }

    function animar() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        actualizar();
        dibujarEscenario();
        dibujarCoche();
        requestAnimationFrame(animar);
    }

    // Permitimos reiniciar la animación desde el botón
    window.reiniciarOier = reiniciar;

    reiniciar();
    animar();
}

// Iniciamos la animación de Oier
iniciarAnimacionOier();
