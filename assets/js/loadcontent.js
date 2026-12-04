
// Accion para crear o editar cualquier Formulario

function ActionToggleDatosMaestros(
  statusActual,
  id,
  callback,
  EndPoint,
  campobd = null,
) {
  const nuevoStatus = statusActual == 1 ? 2 : statusActual == 2 ? 1 : 3;

  // Creamos el contenedor de datos manual
  const datosManuales = new FormData();

  const campo = campobd || "id_dispositivo";

  datosManuales.append(campo, id);
  datosManuales.append("id_status", nuevoStatus);

  const FormnDepa = {
    UrlControl: "http://127.0.0.1:5000/" + EndPoint + "/Toggle",
    Formulario: datosManuales,
    Method: "PUT",
  };

  methodSend(FormnDepa, callback);
}

//---------FUNCIONES DE CAMPOS PARA DISPOSITIVOS---------------//

//Funcion para mostrar campos ocultos de Dispositivos
function PoseeCampos(IDselect, IDCampo, DivOculto) {
  const poseeMarca = $(IDselect).val();
  if (poseeMarca === "Si") {
    $(IDCampo).rules("add", {
      required: true,
    });
    $(DivOculto).show();
  } else {
    $(IDCampo).rules("remove", "required");
    $(DivOculto).hide();
  }
}

//Funcion para validar el codigo y el serial del Dispositivo
function ValidacionUnico(id_campo, id_categoria) {
  const valorCampo = $(id_campo).val();
  const valorCategoria = $(id_categoria).val();

  if (valorCampo.length >= 3) {
    ValidationDispositivoRepetido(valorCampo, valorCategoria);
  }
}

//----------FUNCIONES DE STATUS Y OPCIONES---------------------//

//Funciones para establecer el "Status" del Dispositivo y sus Opciones en la consulta
function estadoBadge(status) {
  if (status === 1) return "bg-success";
  if (status === 2) return "bg-warning";
  if (status === 3) return "bg-danger";
  return "bg-secondary";
}

function optionsActiosUsuario(item, textoAccion, optionEditar) {
  icon =
    item.id_status == 1
      ? '<i class="bi bi-toggle-off"></i> '
      : '<i class="bi bi-toggle-on"></i> ';

  if (item.id_status !== 3) {
    console.log(item);

    let optionAction = `
    <div class="dropdown d-inline-block" style="cursor:pointer;">
      <button class="btn btn-sm btn-icon btn-bg-light btn-active-color-primary" data-bs-toggle="dropdown" aria-expanded="false" style="border: none; background: transparent;">
        <i class="bi bi-three-dots-vertical fs-5 text-muted"></i>
      </button>
      <div class="dropdown-menu dropdown-menu-end shadow-sm border-0">
     
        ${optionEditar}

        <div class="dropdown-divider border-gray-100"></div>
          <a class="dropdown-item Toggle text-info py-1" 
            data-id="${item.cedula}"
            data-status="${item.status_usuario}" >
            ${icon} ${textoAccion}
          </a >

          <a class="dropdown-item Toggle text-danger py-1"
            data-id="${item.cedula}"
            data-status="3">
            <i class="bi bi-trash"></i> Desincorporar
          </a>
      </div>
    </div>
    `;

    return optionAction;
  } else {
    return "";
  }
}

function optionsActios(item, Actions) {
  icon =
    item.statu == "Operativo"
      ? '<i class="bi bi-toggle-off"></i> '
      : '<i class="bi bi-toggle-on"></i> ';
  statu = item.statu == "Operativo" ? "Inoperativo" : "Operativo";

  if (item.statu !== "Dañado") {
    let optionAction = `
    <div class="dropdown d-inline-block" style="cursor:pointer;">
      <button class="btn btn-sm btn-icon btn-bg-light btn-active-color-primary" data-bs-toggle="dropdown" aria-expanded="false" style="border: none; background: transparent;">
        <i class="bi bi-three-dots-vertical fs-5 text-muted"></i>
      </button>
      <div class="dropdown-menu dropdown-menu-end shadow-sm border-0">

        ${Actions}

        <div class="dropdown-divider border-gray-100"></div>
          <a class="dropdown-item Toggle text-info py-1" 
            data-id="${item.id_dispositivo}"
            data-status="${item.id_tipo_status}" >
            ${icon} ${statu}
          </a >

          <a class="dropdown-item Toggle text-danger py-1"
            data-id="${item.id_dispositivo}"
            data-status="3">
            <i class="bi bi-trash"></i> Dañado
          </a>
      </div>
    </div>
    `;

    return optionAction;
  } else {
    return "";
  }
}

//----------------FUNCIONES PRIMCIPALES----------------------//

//metodo para actualizar informacion
function methodSend(Obj, callback = null) {
  event.preventDefault();

  const data = Obj["Formulario"];

  fetch(Obj["UrlControl"], {
    method: Obj["Method"],
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: data,
  })
    .then((response) => response.json())
    .then((data) => {
      console.log(data);

      if (data.status == true) {
        initializeToast(data.mensaje, "success");

        // Si pasamos una función, la ejecutamos ahora
        if (callback && typeof callback === "function") {
          callback(data.respuesta); // Pasamos la respuesta al callback
        }
      } else if (data.status == false) {
        initializeToast(data.mensaje, "danger");
      } else {
        initializeToast(data.mensaje, "danger");
      }
    })

    .catch((error) => {
      initializeToast("No se pudo conectar con el servidor" + error, "danger");
      console.error("Error:", error);
    });

  return true;
}

/* const VISTAS = {
  dispositivo: {
    html: "dispositivo.html",
    modulo: () => import("../js/pages/dispositivo.js"),
    init: (mod) => mod.renderPageDispositivos?.(),
  },
  usuario: {
    html: "usuario.html",
    modulo: () => import("../js/pages/usuario.js"),
    init: (mod) => mod.renderPageUsuario?.(),
  },
}; */

//let controladorActual = null;

// Función para cargar el contenido

/**
 * Mapa de vistas: asocia el nombre de la página con su HTML,
 * la importación dinámica de su módulo JS y la función exportada a ejecutar.
 */
const rutasVistas = {
  dispositivo: {
    html: "dispositivo.html",
    cargarModulo: () => import("./pages/dispositivo.js"),
    ejecutar: (modulo) => modulo.renderPageDispositivos?.(),
  },
  usuario: {
    html: "usuario.html",
    cargarModulo: () => import("./pages/usuario.js"),
    ejecutar: (modulo) => modulo.renderPageUsuario?.(),
  },
};

/**
 * Carga un fragmento HTML dentro de un contenedor (#div) y ejecuta
 * la función exportada de su módulo JS correspondiente.
 *
 * @param {string} nombrePagina - Clave de la vista (ej. "dispositivo", "usuario")
 * @param {string} selectorContenedor - Selector del div destino (ej. "#content-area")
 */
export async function cargarHtmlYModulo(nombrePagina, selectorContenedor = "#content-area") {
  const contenedor = document.querySelector(selectorContenedor);
  if (!contenedor) {
    console.error(`No se encontró el contenedor: ${selectorContenedor}`);
    return;
  }

  const claveLimpia = String(nombrePagina || "").replace(/[^a-zA-Z0-9\-_]/g, "");
  const vista = rutasVistas[claveLimpia];

  if (!vista) {
    console.warn(`No hay configuración registrada para la vista: "${claveLimpia}"`);
    return;
  }

  try {
    // 1. Descarga el HTML y carga el módulo ES en paralelo
    const [respuestaHtml, modulo] = await Promise.all([
      fetch(vista.html),
      vista.cargarModulo(),
    ]);

    if (!respuestaHtml.ok) {
      throw new Error(`Error al cargar ${vista.html} (HTTP ${respuestaHtml.status})`);
    }

    const html = await respuestaHtml.text();

    // 2. Inserta el HTML en el div y ejecuta el export del módulo JS
    contenedor.style.opacity = "0";
    contenedor.innerHTML = html;

    await vista.ejecutar(modulo);

    // 3. Muestra el contenido ya inicializado
    contenedor.style.opacity = "1";
  } catch (error) {
    console.error("Error cargando vista y módulo:", error);
    contenedor.style.opacity = "1";
    contenedor.innerHTML = `<div class="alert alert-danger">No se pudo cargar la sección "${claveLimpia}".</div>`;
  }
}
//---------------------------------------------------------------//

function actualizarContador(input, selectorCounter) {
  const max = input.getAttribute("maxlength");
  const actual = input.value.length;
  const restantes = max - actual;
  document.querySelector(selectorCounter).textContent = `${restantes}/${max}`;
}

function ValidationDispositivoRepetido(valor, tipo_dispositivo) {
  const url =
    "http://localhost:5000/dispositivos/existe/" +
    valor +
    "/" +
    tipo_dispositivo;

  fetch(url, {
    method: "GET",
  })
    .then((response) => {
      if (!response.ok) throw new Error("Error en la red");
      return response.json();
    })
    .then((data) => {
      if (data.status == true) {
        initializeToast("El Código o Serial de activo ya Existe.", "danger");
      }
    })
    .catch((error) => {
      initializeToast("Hubo un problema con la consulta:" + error, "danger");
      console.error("Hubo un problema con la consulta:", error);
    });
}

function togglepassword() {
  var password = document.getElementById("Passwd");
  var confirm_password = document.getElementById("PasswdConfirm");
  if (password.type === "password") {
    password.type = "text";
    confirm_password.type = "text";
  } else {
    confirm_password.type = "password";
    password.type = "password";
  }
}
