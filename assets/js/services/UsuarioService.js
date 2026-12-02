// Importas tu función genérica (si está en otro archivo) o la mantienes arriba
import { request } from '../services/RequestService.js';

const pathUsuario = "usuarios"

export function GetAjaxUser() {
  console.log("GetAjaxUser called");
  return {
    url: `${window.CONFIG.API_URL}/usuarios/listar`, // La ruta a tu script o backend
    type: 'GET',
    data: function (d) {

      return {
        // Mapeas los nombres que tu backend en Python espera recibir
        offset: d.start,                      // Índice de inicio (OFFSET)
        limit: d.length,                      // Cantidad de filas a traer (LIMIT)
        search: $("#searchTable").val() || "", // Captura el valor del input de búsqueda
      };
    },
    dataSrc: function (json) {

      json.recordsTotal = json[1];
      json.recordsFiltered = json[1];

      return json[0];
    },
    // Interceptamos la respuesta del backend para actualizar los contadores en pantalla

  }
}

export async function GetUser(endpoint) {
  return await request(`${pathUsuario}/${endpoint}`, "GET");
}

export function PostUser(datos) {
  return request(`${pathUsuario}/crear`, "POST", datos);
}

export async function PutUser(datos, endpoint) {
  return await request(`${pathUsuario}/${endpoint}`, "PUT", datos);
}

// ¡E incluso puedes agregar un DELETE gratis y muy fácil!
export async function DeleteUser(endpoint) {
  return await request(`${pathUsuario}/${endpoint}`, "DELETE");
}