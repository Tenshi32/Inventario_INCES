/**
 * DispositivoService.js
 */

// Importas tu función genérica (si está en otro archivo) o la mantienes arriba
import { request } from "../services/RequestService.js";

const pathDipositivo = "dispositivos";

export function GetAjaxDevice() {
  let searchTimer = null;

  $("#searchTable").on("keyup input", function () {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      const tabla = $("#MyTableDispositivo").DataTable();
      tabla.ajax.reload(null, true); // true vuelve a la primera página al buscar
    }, 250);
  });

  $("#filtroTipo").on("change", function () {
    const tabla = $("#MyTableDispositivo").DataTable();
    tabla.ajax.reload(null, true);
  });
  
  return {
    url: `${window.CONFIG.API_URL}/dispositivos/listar`, // La ruta a tu script o backend
    type: "GET",
    data: function (d) {
      return {
        // Mapeas los nombres que tu backend en Python espera recibir
        offset: d.start, // Índice de inicio (OFFSET)
        limit: d.length, // Cantidad de filas a traer (LIMIT)
        search: $("#searchTable").val(), // Captura el valor del input de búsqueda
        tipo: $("#filtroTipo").val(), // Opcional: término de búsqueda
      };
    },
    dataSrc: function (json) {
      json.recordsTotal = json[1];
      json.recordsFiltered = json[1];

      return json[0];
    },

    // Interceptamos la respuesta del backend para actualizar los contadores en pantalla
  };
}

export async function GetDevice(endpoint) {
  return await request(`${pathDipositivo}/${endpoint}`, "GET");
}

export function PostDevice(datos) {
  return request(`${pathDipositivo}/crear`, "POST", datos);
}

export async function PutDevice(datos, endpoint) {
  return await request(`${pathDipositivo}/${endpoint}`, "PUT", datos);
}

// ¡E incluso puedes agregar un DELETE gratis y muy fácil!
export async function DeleteDevice(endpoint) {
  return await request(`${pathDipositivo}/${endpoint}`, "DELETE");
}

export async function PostReportDevice(endpoint, datos) { 
  const baseUrl = window.CONFIG?.API_URL || "";
  const url = `${baseUrl}/${pathDipositivo}/${endpoint}`;

  const response = await fetch(url, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(datos),
  });

  if (!response.ok) {
    let mensajeError = `Error HTTP ${response.status}`;
    try {
      const dataError = await response.json();
      mensajeError = dataError.error || mensajeError;
    } catch (_) {
      // Si el error no viene como JSON, se mantiene el mensaje por defecto
    }
    throw new Error(mensajeError);
  }

  return await response.blob();
}