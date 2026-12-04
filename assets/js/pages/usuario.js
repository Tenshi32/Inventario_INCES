import { initTooltips } from "../components/TooltipsComponente.js"
import { initDataTable } from "../components/DatatableComponente.js"
import { GetAjaxUser, GetUser, PostUser, PutUser } from "../services/UsuarioService.js"


// Funciones que trae del servidor los datos 
function datosUsuario() {

  const column = [
    {
      data: 'cedula', render: function (data, _type, row) {
        return `<span class="fw-bold fs-6">${data || '-'}</span>`;
      }
    },
    {
      data: 'nombre', render: function (data, type, row) {
        return `<span class="text-secondary fw-medium">${data || '-'}</span>`;
      }
    },
    {
      data: 'apellido', render: function (data, type, row) {
        return `<span class="text-secondary fw-medium">${data || '-'}</span>`;
      }
    },
    {
      data: 'correo', render: function (data, type, row) {
        return `<span class="badge bg-light text-dark border border-gray-200">${data || '-'}</span>`;
      }
    },
    {
      data: 'cargo', render: function (data, type, row) {
        return `<span class="text-muted font-monospace small">${data || 'S/N'}</span>`;
      }
    },
    {
      data: 'telefono', render: function (data, type, row) {
        return `<span class="text-muted font-monospace small">${data || 'S/N'}</span>`;
      }
    },
    {
      data: null, orderable: false, render: function (data, type, row) {
        const optionEditar = `
          <a class="dropdown-item py-2 UsuarioEditar text-primary" href="#" 
             data-cedula="${row.cedula}">
            <i class="bi bi-pencil me-2"></i>Editar 
          </a>`;

        const optionDetalle = `
          <a class="dropdown-item py-2 UsuarioVerDetalle text-info" href="#" 
             data-cedula="${row.cedula}" data-all="${row}">
            <i class="bx bx-show me-2"></i>Ver Detalle 
          </a>`;

        let Actions = optionEditar + optionDetalle;

        return `${optionsActios(row, Actions)}`;
      }
    }
  ]
  // ifo = datosUsuario
  // console.log();

  const ajaxConfig = GetAjaxUser()

  initDataTable('#MyTableUsers', column, ajaxConfig);

}

// Función que inicializa todo lo del módulo de dispositivos
export function renderPageUsuario() {
  if (!$("#pageUsuario").length) return; // Si no estamos en la vista, no hace nada

  var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
  initTooltips(tooltipTriggerList);

  // initSelect2("modelo_producto", "DispositivoModal");
  datosUsuario();

  // datosMarcas();
  // datosTipoDispositivos();


  // Validación del Formulario
  // $("#formDispositivo").validate({
  //   rules: {
  //     cd_dispositivo: { minlength: 3, maxlength: 20 },
  //     status: { required: true },
  //     posee_marca: { required: true },
  //     posee_modelo: { required: true },
  //     posee_serial: { required: true },
  //     serial_producto: { minlength: 6 },
  //   },
  //   messages: {
  //     cd_dispositivo: {
  //       minlength: "El código debe tener al menos 3 caracteres",
  //       maxlength: "El código no puede exceder 20 caracteres"
  //     },
  //     status: { required: "El estado es obligatorio" },
  //     posee_marca: { required: "Indique si posee o no marca" },
  //     posee_modelo: { required: "Indique si posee o no modelo" },
  //     posee_serial: { required: "Indique si posee o no número de serie" },
  //     marca_producto: { required: "La marca es obligatoria" },
  //     modelo_producto: { required: "El modelo es obligatorio" },
  //     serial_producto: {
  //       required: "El número de serie es obligatorio",
  //       minlength: "El número de serie debe tener al menos 6 caracteres"
  //     },
  //   },
  //   errorElement: 'span',
  //   errorPlacement: function (error, element) {
  //     error.addClass('invalid-feedback');
  //     element.closest('.form-group').append(error);
  //   },
  //   highlight: function (element) {
  //     $(element).addClass('is-invalid');
  //   },
  //   unhighlight: function (element) {
  //     $(element).removeClass('is-invalid');
  //   }
  // });

}
// ==========================================
// 1. EVENTO PARA NUEVO REGISTRO (CREAR)
// ==========================================
$('#DivUsuario').on("click", "#openCreate", function (event) {
  // Resetear el formulario completamente
  const form = document.getElementById("formUsuario");
  if (form) form.reset();

  $("#ModalLabel").text("Crear Empleado");

  // Forzar vaciado de inputs clave e hidden
  $("#created").val("");
  $("#cedula").val("");
  $("#status").val("1");
  $("#nombre").val("");
  $("#apellido").val("");
  $("#cargo").val("");
  $("#telefono").val("");

  // Configurar el botón maestro para creación
  $("#buttomMaster")
    .text("Guardar Empleado")
    .removeClass("btn-warning")
    .addClass("btn-primary").attr("action", "create");

  $("#UsuarioModal").modal("show");
});

// VERIFICAR CEDULA
function ValidacionUnicoUsuario(id_campo) {

  const ajaxConfig = GetUser()

  // let data = await GetDevice("buscar/" + $(this).data("id_dispositivo"));
  
  const valorCampo = $(id_campo).val();

  if (valorCampo.length >= 3) {

    const url = "http://localhost:5000/Usuario/Existencia?valorBuscar=" + valorCampo ;

    fetch(url, {
      method: "GET",
    })

      .then(response => {
        if (!response.ok) throw new Error("Error en la red");
        return response.json();
      })

      .then(data => {
        if (data != null) {
          initializeToast("La Cedula o Telefono ya Existe.", "danger");
        }
      })

      .catch(error => {
        initializeToast("Hubo un problema con la consulta:" + error, "danger");
        console.error("Hubo un problema con la consulta:", error);
      });
  }

}