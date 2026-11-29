// Implementación web del modelo del Agente sobre Firebase AI Logic con
// GoogleAIBackend (Gemini Developer API, capa gratis, plan Spark) por el SDK
// firebase/ai que ya trae firebase@13.4.0 (spec #107, ADR-0018). Manda la
// conversación completa en cada generateContent y devuelve los functionCalls
// como llamadas de herramienta: el bucle lo hace el orquestador, no el modo
// automático del SDK. No inicializa App Check: queda fuera solo del MVP.
// Dos exigencias de los modelos Gemini 3 que la API rechaza con 400:
// - los functionResponse van con rol 'user' (el rol 'function' ya no se
//   acepta: «Role 'function' is not supported»);
// - cada functionCall devuelto en el historial lleva su thoughtSignature
//   («Function call is missing a thought_signature»).
import {
  getAI,
  getGenerativeModel,
  GoogleAIBackend,
  type Content,
  type FunctionDeclaration,
} from 'firebase/ai';

import { firebase } from '../datos/firebase';
import { MODELO_AGENTE } from './config';
import { DECLARACIONES_HERRAMIENTAS } from './declaraciones';
import type { MensajeAgente, ModeloAgente, RespuestaModelo } from './modelo';

// functionResponse pide response como objeto: lo que no sea objeto va
// envuelto en { resultado }.
function respuestaDeHerramienta(resultado: unknown): Record<string, unknown> {
  if (resultado && typeof resultado === 'object' && !Array.isArray(resultado)) {
    return resultado as Record<string, unknown>;
  }
  return { resultado };
}

function contenidoDe(mensajes: MensajeAgente[]): Content[] {
  return mensajes.map((mensaje) => {
    if (mensaje.rol === 'persona') {
      return { role: 'user', parts: [{ type: 'text' as const, text: mensaje.texto }] };
    }
    if (mensaje.rol === 'herramienta') {
      return {
        role: 'user',
        parts: mensaje.resultados.map((resultado) => ({
          type: 'functionResponse' as const,
          functionResponse: {
            id: resultado.id,
            name: resultado.nombre,
            response: respuestaDeHerramienta(resultado.resultado),
          },
        })),
      };
    }
    if ('texto' in mensaje) {
      return { role: 'model', parts: [{ type: 'text' as const, text: mensaje.texto }] };
    }
    return {
      role: 'model',
      // thoughtSignature no está en los tipos públicos del SDK, pero el SDK
      // la manda tal cual al servidor.
      parts: mensaje.llamadas.map((llamada) => ({
        type: 'functionCall' as const,
        functionCall: { id: llamada.id, name: llamada.nombre, args: llamada.argumentos },
        ...(llamada.firma ? { thoughtSignature: llamada.firma } : {}),
      })),
    };
  });
}

type ParteCruda = { functionCall?: { id?: string; name: string; args?: object }; thoughtSignature?: string };

export function crearModeloFirebaseAI(): ModeloAgente {
  const ai = getAI(firebase, { backend: new GoogleAIBackend() });
  const modelo = getGenerativeModel(ai, { model: MODELO_AGENTE });
  return {
    async enviar({ instrucciones, herramientas, mensajes }): Promise<RespuestaModelo> {
      const r = await modelo.generateContent({
        contents: contenidoDe(mensajes),
        systemInstruction: instrucciones,
        tools: [{ functionDeclarations: herramientas as unknown as FunctionDeclaration[] }],
      });
      // Se leen las partes crudas y no functionCalls(), que pierde la firma.
      const partes = (r.response.candidates?.[0]?.content?.parts ?? []) as ParteCruda[];
      const llamadas = partes.filter((parte) => parte.functionCall);
      if (llamadas.length > 0) {
        return {
          tipo: 'herramientas',
          llamadas: llamadas.map(({ functionCall, thoughtSignature }) => ({
            id: functionCall!.id,
            nombre: functionCall!.name,
            argumentos: (functionCall!.args ?? {}) as Record<string, unknown>,
            ...(thoughtSignature ? { firma: thoughtSignature } : {}),
          })),
        };
      }
      return { tipo: 'texto', texto: r.response.text() };
    },
  };
}
