
//------------------PLUGINS DE DECORACION-----------------------//
function initializeTooltips(tooltipTriggerList) {
  tooltipTriggerList.map(function (tooltipTriggerEl) {
    return new bootstrap.Tooltip(tooltipTriggerEl)
  })
}

function initializeSelect2(selectId) {
  const select = document.getElementById(selectId);
  if (select) {
    $(select).select2({
      width: '100%',
    });
  }
}

function initializeDataTable(IDtable, column, method) {

  if ($.fn.DataTable.isDataTable(IDtable)) {
    $(IDtable).DataTable().destroy();
  }

  const table = $(IDtable).DataTable({
    pageLength: 5,
    ordering: false,
    responsive: true,
    dom: 'tp',

    processing: true,
    serverSide: true,
    ajax: method,

    columns: column,

    language: {
      processing: "Procesando...",
      search: "Buscar:",
      lengthMenu: "Mostrar _MENU_ registros",
      info: "Mostrando _START_ a _END_ de _TOTAL_ switches",
      infoEmpty: "Mostrando 0 a 0 de 0 switches",
      infoFiltered: "(filtrado de un total de _MAX_ registros)",
      loadingRecords: "Cargando...",
      zeroRecords: "No se encontraron resultados",
      emptyTable: "Ningún dato disponible en esta tabla",
      paginate: {
        first: "Primero",
        previous: '<i class="bi bi-chevron-left"></i>', // Icono moderno para anterior
        next: '<i class="bi bi-chevron-right"></i>',    // Icono moderno para siguiente
        last: "Último"
      }
    },

  });

  // Conectar tu input de búsqueda personalizado con el filtro de la tabla
  // Cada vez que cambie el input de búsqueda, recargamos la tabla vía AJAX
  $('#searchTable').off('input').on('input', function () {
    table.ajax.reload();
  });

  // Cada vez que cambie el select de estado, recargamos la tabla
  $('#filtroEstado').off('change').on('change', function () {
    table.ajax.reload();
  });

  // Cada vez que cambie el select de tipo, recargamos la tabla
  $('#filtroTipo').off('change').on('change', function () {
    table.ajax.reload();
  });

  return table;

}

//--------------MENSAJE DE REPUESTA DEL SERVIDOR---------------//

//Metodo de repuesta del servidor con Toast
function initializeToast(message, estado) {

  const ToastIcon = (estado == "danger") ? "exclamation-triangle-fill" : "check-circle";

  const Toast = $("#MyToast")
  const ToartConted = `
        <div class="toast align-items-center bg-${estado} text-white border-0" role="alert" aria-live="assertive"
          aria-atomic="true">
          <div class="d-flex">
            <div class="toast-body d-flex align-items-center">
              <i class="bi bi-${ToastIcon} me-2 fs-5"></i>
              <span>${message} </span>
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"
              aria-label="Close"></button>
          </div>
        </div>`;

  const $nuevoToast = $(ToartConted).appendTo(Toast);

  let bootstrapToast = new bootstrap.Toast($nuevoToast[0], {
    delay: 4000,   // Tiempo en milisegundos (4 segundos)
    autohide: true // Asegura que se oculte automáticamente
  });

  bootstrapToast.show();

  $nuevoToast.on("hidden.bs.toast", function () {
    $(this).remove();
  })
}

//-------------FUNCIONES PARA ACCIONES DE CRUD-----------------//

// Accion para crear o editar cualquier Formulario

// Accion para cambiar de estado en cualquier dispositivo
function ActionToggle(statusActual, id, callback) {

  const nuevoStatus = (statusActual == 1) ? 2 : (statusActual == 2) ? 1 : 3;

  // Creamos el contenedor de datos manual
  const datosManuales = new FormData();

  datosManuales.append("id_dispositivo", id);
  datosManuales.append("status", nuevoStatus);

  const FormnDepa = {
    UrlControl: "http://127.0.0.1:5000/Dispositivos/Toggle",
    Formulario: datosManuales,
    Method: "PUT",
  };

  methodSend(FormnDepa, callback);
}

function ActionToggleDatosMaestros(statusActual, id, callback, EndPoint, campobd = null) {

  const nuevoStatus = (statusActual == 1) ? 2 : (statusActual == 2) ? 1 : 3;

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
      required: true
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
  if (status === 1) return 'bg-success';
  if (status === 2) return 'bg-warning';
  if (status === 3) return 'bg-danger';
  return 'bg-secondary';
}

function optionsActiosUsuario(item, textoAccion, optionEditar) {

  icon = (item.id_status == 1) ? '<i class="bi bi-toggle-off"></i> ' : '<i class="bi bi-toggle-on"></i> ';

  if (item.id_status !== 3) {

    console.log(item)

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
    `

    return optionAction;

  } else {

    return '';

  }

}

function optionsActios(item, Actions) {

  icon = (item.statu == "Operativo") ? '<i class="bi bi-toggle-off"></i> ' : '<i class="bi bi-toggle-on"></i> ';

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
            ${icon} ${item.statu}
          </a >

          <a class="dropdown-item Toggle text-danger py-1"
            data-id="${item.id_dispositivo}"
            data-status="3">
            <i class="bi bi-trash"></i> Dañado
          </a>
      </div>
    </div>
    `

    return optionAction;

  } else {

    return '';

  }

}

//----------------FUNCIONES PRIMCIPALES----------------------//

//metodo para actualizar informacion
function methodSend(Obj, callback = null) {
  event.preventDefault();

  const data = Obj["Formulario"]

  fetch(Obj["UrlControl"], {
    method: Obj["Method"],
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

// Función para cargar el contenido
async function loadContent(pageName, currentController = null) {

  const contentArea = $("#content-area");
  const loader = $("#loader-overlay");

  if (currentController) {
    currentController.abort();
  }
  currentController = new AbortController();

  loader.fadeIn(200);

  const sanitizedPage = pageName.replace(/[^a-zA-Z0-9\-_]/g, "");
  const filepath = `${sanitizedPage}.html`; // Ajusta la ruta según tu estructura

  // 3. Simular el "include" usando fetch
  try {

    const response = await fetch(filepath, { signal: currentController.signal });

    if (!response.ok) {
      throw new Error(`Error HTTP: ${response.status}`);
    }

    const html = await response.text();
    contentArea.hide().html(html).fadeIn(300);

    if (sanitizedPage === "dispositivo") {
      const dispositivoModule = await import('../js/pages/dispositivo.js');
      if (typeof dispositivoModule.renderPageDispositivos === 'function') {
        dispositivoModule.renderPageDispositivos();
      }
    }
    else if (sanitizedPage === "usuario") {
      const dispositivoModule = await import('../js/pages/usuario.js');
      if (typeof dispositivoModule.renderPageUsuario === 'function') {
        dispositivoModule.renderPageUsuario();
      }
    }

  } catch (error) {
    if (error.name === 'AbortError') {
      console.log('Navegación interrumpida por el usuario.');
      return; // No mostrar error si fue cancelado a propósito
    }

    console.error("No se pudo cargar la vista:", error);

    // Carga limpia del 404 usando también fetch en lugar de mezclar jQuery
    try {
      const errorResponse = await fetch('404.html');
      const errorHtml = await errorResponse.text();
      contentArea.html(errorHtml);
    } catch (err) {
      contentArea.html("<div class='alert alert-danger'>Página no encontrada y sin vista de error disponible.</div>");
    }

  } finally {
    loader.fadeOut(200);
  }
}

//---------------------------------------------------------------//

function actualizarContador(input, selectorCounter) {
  const max = input.getAttribute('maxlength');
  const actual = input.value.length;
  const restantes = max - actual;
  document.querySelector(selectorCounter).textContent = `${restantes}/${max}`;
}

function ValidationDispositivoRepetido(valor, tipo_dispositivo) {

  const url = "http://localhost:5000/Dispositivos/ExistenciaDispositivo?valorBuscar=" + valor + "&tipo_dispositivo=" + tipo_dispositivo;

  fetch(url, {
    method: "GET",
  })
    .then(response => {
      if (!response.ok) throw new Error("Error en la red");
      return response.json();
    })
    .then(data => {

      if (data != null) {

        initializeToast("El Código o Serial de activo ya Existe.", "danger");

      }

    })
    .catch(error => {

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

function selectModelos(nameTable) {
  // 1. URL de tu servidor Flask
  const url = "http://127.0.0.1:5000/" + nameTable + "/All";

  fetch(url, {
    method: "GET",
  })
    .then(response => {
      if (!response.ok) throw new Error("Error en la red");
      return response.json();
    })
    .then(data => {

      let respuesta = data;
      return respuesta;

    })
    .catch(error => {
      console.error("Hubo un problema con la consulta:", error);
    });
}

function selectDependiente(nameTable, idForeignKey1) {
  // 1. URL de tu servidor Flask
  const url = "http://127.0.0.1:5000/" + nameTable + "/ForDivice?marca=" + idForeignKey1;

  fetch(url, {
    method: "GET",
  })
    .then(response => {
      if (!response.ok) throw new Error("Error en la red");
      return response.json();
    })
    .then(data => {

      return data;

    })
    .catch(error => {
      console.error("Hubo un problema con la consulta:", error);
    });
}
